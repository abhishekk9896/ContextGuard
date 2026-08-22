import subprocess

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
                    "description": "Relative path to the target file in the repository."
                }
            },
            "required": ["file_path"]
        }
    }
}


def get_git_log(file_path: str) -> str:
    """Executes git log on a file to retrieve the commit history."""
    try:
        result = subprocess.run(
            ["git", "log", "-n", "5", "--oneline", "--", file_path],
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout if result.stdout else f"No git log history found for {file_path}."
    except Exception as e:
        return f"Error retrieving git history for {file_path}: {str(e)}"