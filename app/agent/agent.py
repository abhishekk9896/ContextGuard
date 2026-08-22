import json
import os
from dotenv import load_dotenv
from openai import OpenAI
from app.tools.repository import READ_FILE_TOOL, read_file_content
from app.tools.git_history import GIT_LOG_TOOL, get_git_log

load_dotenv()


def run_contextguard_agent(security_finding: str) -> dict:
    """Agent loop using OpenRouter with repository reading, Git inspection tools, and structured JSON output."""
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
        "Your final response MUST be a valid JSON object matching this exact structure:\n"
        "{\n"
        '  "severity": "CRITICAL" | "HIGH" | "MEDIUM" | "LOW",\n'
        '  "title": "Short title of the finding",\n'
        '  "file_path": "path/to/file",\n'
        '  "summary": "Brief summary of the security risk",\n'
        '  "root_cause": "Explanation of why this code is vulnerable",\n'
        '  "git_context": "Summary of recent commit history for this file",\n'
        '  "remediation_patch": "Corrected code snippet to resolve the issue"\n'
        "}\n"
        "Do not wrap the JSON response in markdown code blocks like ```json ... ```. Return raw JSON."
    )

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"Investigate this security finding: {security_finding}"}
    ]

    available_tools = [READ_FILE_TOOL, GIT_LOG_TOOL]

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

                if function_name == "read_file":
                    file_path = function_args.get("file_path")
                    tool_output = read_file_content(file_path)
                elif function_name == "get_git_log":
                    file_path = function_args.get("file_path")
                    tool_output = get_git_log(file_path)
                else:
                    tool_output = f"Unknown tool: {function_name}"

                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "name": function_name,
                    "content": str(tool_output)
                })
        else:
            raw_content = response_message.content.strip()
            # Clean potential markdown block formatting if present
            if raw_content.startswith("```"):
                raw_content = raw_content.strip("`").removeprefix("json").strip()
            try:
                return json.loads(raw_content)
            except json.JSONDecodeError:
                return {"raw_analysis": response_message.content}

    return {"error": "Agent reached maximum tool-use turns without reaching a conclusion."}