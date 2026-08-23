import json
import os

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import ValidationError

from app.agent.prompts import SYSTEM_PROMPT
from app.models.schemas import SecurityAssessment
from app.tools.environment import ENVIRONMENT_TOOL
from app.tools.git_diff import GIT_DIFF_TOOL
from app.tools.git_history import GIT_LOG_TOOL
from app.tools.patcher import PATCH_TOOL
from app.tools.registry import TOOL_REGISTRY
from app.tools.repository import READ_FILE_TOOL
from app.tools.scanner import SCANNER_TOOL
from app.tools.search import SEARCH_TOOL

load_dotenv()


def run_contextguard_agent(security_finding: str) -> dict:
    """Agent loop supporting official OpenAI GPT-4o with OpenRouter fallback, tool calling, and self-correction."""
    openai_key = os.getenv("OPENAI_API_KEY")
    openrouter_key = os.getenv("OPENROUTER_API_KEY")

    if openai_key:
        client = OpenAI(api_key=openai_key)
        model_name = os.getenv("OPENAI_MODEL", "gpt-4o")
    elif openrouter_key:
        client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=openrouter_key)
        model_name = os.getenv("OPENROUTER_MODEL", "openrouter/free")
    else:
        raise ValueError(
            "Neither OPENAI_API_KEY nor OPENROUTER_API_KEY was found in environment."
        )

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {
            "role": "user",
            "content": f"Investigate this security finding: {security_finding}",
        },
    ]

    available_tools = [
        READ_FILE_TOOL,
        GIT_LOG_TOOL,
        GIT_DIFF_TOOL,
        SEARCH_TOOL,
        ENVIRONMENT_TOOL,
        SCANNER_TOOL,
        PATCH_TOOL,
    ]

    for turn in range(5):
        response = client.chat.completions.create(
            model=model_name,
            messages=messages,
            tools=available_tools,
            tool_choice="auto",
        )

        response_message = response.choices[0].message
        messages.append(response_message)

        if response_message.tool_calls:
            for tool_call in response_message.tool_calls:
                function_name = tool_call.function.name
                function_args = json.loads(tool_call.function.arguments)

                if function_name in TOOL_REGISTRY:
                    tool_func = TOOL_REGISTRY[function_name]
                    tool_output = tool_func(**function_args)
                else:
                    tool_output = (
                        f"Error: Tool '{function_name}' not found in registry."
                    )

                messages.append(
                    {
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "name": function_name,
                        "content": str(tool_output),
                    }
                )
        else:
            raw_content = (
                response_message.content.strip() if response_message.content else ""
            )

            # Strip markdown formatting if present
            if "{" in raw_content and "}" in raw_content:
                start_idx = raw_content.find("{")
                end_idx = raw_content.rfind("}") + 1
                raw_content = raw_content[start_idx:end_idx]

            try:
                parsed_json = json.loads(raw_content)
                validated_assessment = SecurityAssessment(**parsed_json)
                return validated_assessment.model_dump()
            except (json.JSONDecodeError, ValidationError) as err:
                # Feedback loop: prompt the model to re-format correctly on the next turn
                messages.append(
                    {
                        "role": "user",
                        "content": (
                            f"Your previous response was invalid and failed schema validation with error: {err}\n\n"
                            "Please respond again with ONLY a valid raw JSON object matching these exact keys: "
                            "severity, title, file_path, summary, root_cause, git_context, remediation_patch. "
                            "severity must be one of: CRITICAL, HIGH, MEDIUM, LOW. "
                            "Do not include markdown or extra conversational text."
                        ),
                    }
                )

    raise RuntimeError(
        "Agent reached maximum turns without producing a valid SecurityAssessment. "
        "The model failed to return schema-compliant JSON after all allowed attempts."
    )
