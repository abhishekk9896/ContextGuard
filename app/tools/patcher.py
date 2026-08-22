from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent


def apply_code_patch(file_path: str, new_content: str) -> str:
    """Overwrites or updates a target file with corrected remediation code."""
    try:
        target_path = (PROJECT_ROOT / file_path).resolve()

        if not str(target_path).startswith(str(PROJECT_ROOT)):
            return f"Error: Path '{file_path}' is outside repository root."

        if not target_path.exists():
            return f"Error: Target file '{file_path}' does not exist."

        with open(target_path, "w", encoding="utf-8") as f:
            f.write(new_content)

        return f"Successfully applied patch to '{file_path}'."
    except Exception as e:
        return f"Error applying patch to '{file_path}': {str(e)}"


PATCH_TOOL = {
    "type": "function",
    "function": {
        "name": "apply_code_patch",
        "description": "Applies a verified remediation code patch directly to a file in the repository.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Relative path to target file, e.g., 'test_infrastructure.tf'."
                },
                "new_content": {
                    "type": "string",
                    "description": "The updated file content incorporating the security fix."
                }
            },
            "required": ["file_path", "new_content"]
        }
    }
}