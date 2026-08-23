import subprocess
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent


def get_git_log(file_path: str) -> str:
    """Retrieves recent git commit history for a specific file."""
    try:
        result = subprocess.run(
            ["git", "log", "-n", "5", "--oneline", "--", file_path],
            cwd=PROJECT_ROOT,
            capture_output=True,
            text=True,
            timeout=10,
        )

        if result.returncode != 0:
            return (
                f"Error executing git log: {result.stderr.strip() or 'unknown error'}"
            )

        output = result.stdout.strip()
        if not output:
            return f"No git log history found for {file_path}."

        return output[:1500]  # Limit for LLM context

    except Exception as e:
        return f"Error retrieving git history for {file_path}: {e!s}"


GIT_LOG_TOOL = {
    "type": "function",
    "function": {
        "name": "get_git_log",
        "description": "Retrieves recent git commit log history for a specific file to understand who made changes and why.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Relative path to the target file in the repository.",
                }
            },
            "required": ["file_path"],
        },
    },
}
