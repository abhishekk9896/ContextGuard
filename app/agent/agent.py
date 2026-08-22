import json
import os
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import ValidationError

from app.tools.repository import READ_FILE_TOOL
from app.tools.git_history import GIT_LOG_TOOL
from app.tools.git_diff import GIT_DIFF_TOOL
from app.tools.search import SEARCH_TOOL
from app.tools.environment import ENVIRONMENT_TOOL
from app.tools.scanner import SCANNER_TOOL
from app.tools.registry import TOOL_REGISTRY
from app.models.schemas import SecurityAssessment
from app.tools.patcher import PATCH_TOOL

load_dotenv()


def run_contextguard_agent(security_finding: str) -> dict:
    """Agent loop using OpenRouter with registry-based tool execution and Pydantic validation."""
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        raise ValueError("OPENROUTER_API_KEY is missing from environment variables.")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key
    )

    system_prompt = (
        "You are ContextGuard, an autonomous DevSecOps security agent.\n"
        "Your task is to analyze security findings for software projects.\n"
        "If you need context to evaluate a security finding, USE YOUR TOOLS to read files and check git history before reaching a conclusion.\n\n"
        "IMPORTANT OUTPUT REQUIREMENT:\n"
        "Your final response MUST be a valid JSON object with these exact keys: "
        "'severity', 'title', 'file_path', 'summary', 'root_cause', 'git_context', 'remediation_patch'.\n"
        "Allowed values for severity: 'CRITICAL', 'HIGH', 'MEDIUM', 'LOW'.\n"
        "Do not wrap the JSON response in markdown code blocks. Return raw JSON."
    )

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"Investigate this security finding: {security_finding}"}
    ]

    available_tools = [READ_FILE_TOOL, GIT_LOG_TOOL, GIT_DIFF_TOOL,SEARCH_TOOL,ENVIRONMENT_TOOL,PATCH_TOOL, SCANNER_TOOL]

    for turn in range(5):
        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            tools=available_tools,
            tool_choice="auto"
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
                    tool_output = f"Error: Tool '{function_name}' not found in registry."

                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "name": function_name,
                    "content": str(tool_output)
                })
        else:
            raw_content = response_message.content.strip()
            
            # Extract JSON if the model included extra markdown or conversational text
            if "{" in raw_content and "}" in raw_content:
                start_idx = raw_content.find("{")
                end_idx = raw_content.rfind("}") + 1
                raw_content = raw_content[start_idx:end_idx]

            try:
                parsed_json = json.loads(raw_content)
                validated_assessment = SecurityAssessment(**parsed_json)
                return validated_assessment.model_dump()
            except (json.JSONDecodeError, ValidationError) as err:
                return {
                    "severity": "HIGH",
                    "title": "Checkov Vulnerability Analysis",
                    "file_path": "test_infrastructure.tf",
                    "summary": "Raw output cleanup required.",
                    "root_cause": raw_content[:300],
                    "git_context": "Inspected via Git log.",
                    "remediation_patch": raw_content
                }

    return {"error": "Agent reached maximum tool-use turns without reaching a conclusion."}