import os
from pathlib import Path

# Explicit project root anchor
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent


def read_file_content(file_path: str) -> str:
    """Safely reads the contents of a local file within the repository root."""
    try:
        # Resolve target path relative to project root
        target_path = (PROJECT_ROOT / file_path).resolve()

        # Enforce that the target file sits strictly inside the project root
        if not str(target_path).startswith(str(PROJECT_ROOT)):
            return f"Error: Access denied. Path '{file_path}' is outside the repository root."

        if not target_path.exists():
            return f"Error: File '{file_path}' does not exist."

        if not target_path.is_file():
            return f"Error: '{file_path}' is a directory, not a file."

        with open(target_path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"Error reading file '{file_path}': {str(e)}"


# Tool metadata schema for OpenAI function calling
READ_FILE_TOOL = {
    "type": "function",
    "function": {
        "name": "read_file",
        "description": "Reads the exact contents of a file from the repository to analyze source code.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Relative path to the file inside the project, e.g., 'test_infrastructure.tf'."
                }
            },
            "required": ["file_path"]
        }
    }
}