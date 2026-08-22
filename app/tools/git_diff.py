import subprocess
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent


def get_git_diff(file_path: str = None, commit_hash: str = "HEAD~1") -> str:
    """Retrieves git diff for a specific file or commit to inspect code changes."""
    try:
        # Build git diff command
        cmd = ["git", "diff", commit_hash]
        if file_path:
            cmd.extend(["--", file_path])

        result = subprocess.run(
            cmd,
            cwd=PROJECT_ROOT,
            capture_output=True,
            text=True,
            timeout=10
        )

        if result.returncode != 0:
            return f"Error executing git diff: {result.stderr}"

        output = result.stdout.strip()
        if not output:
            return f"No git diff found for target: {file_path or commit_hash}"

        return output[:2000]  # Limit output length for LLM context limits
    except Exception as e:
        return f"Error fetching git diff: {str(e)}"


# OpenAI Tool Definition
GIT_DIFF_TOOL = {
    "type": "function",
    "function": {
        "name": "get_git_diff",
        "description": "Fetches the exact git diff / code changes for a file or commit to analyze what changed recently.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Optional file path to restrict diff output, e.g., 'test_infrastructure.tf'."
                },
                "commit_hash": {
                    "type": "string",
                    "description": "Commit reference to compare against, defaults to 'HEAD~1'."
                }
            },
            "required": []
        }
    }
}