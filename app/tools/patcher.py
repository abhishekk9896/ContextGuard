from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent

# Only these file types may be modified by the agent
ALLOWED_EXTENSIONS = {".tf", ".bicep", ".json", ".yaml", ".yml"}


def apply_code_patch(file_path: str, new_content: str) -> str:
    """
    Safely overwrites a target IaC / config file with remediation code.
    Restricted to allow-listed extensions and paths inside the project root.
    """
    try:
        # Normalize and resolve the target path
        target_path = (PROJECT_ROOT / file_path).resolve()

        # Stronger path confinement (Python 3.9+)
        if not target_path.is_relative_to(PROJECT_ROOT):
            return f"Error: Path '{file_path}' is outside the repository root."

        # Must be an existing file
        if not target_path.exists():
            return f"Error: Target file '{file_path}' does not exist."

        if not target_path.is_file():
            return f"Error: '{file_path}' is not a regular file."

        # Extension allow-list
        if target_path.suffix.lower() not in ALLOWED_EXTENSIONS:
            allowed = ", ".join(sorted(ALLOWED_EXTENSIONS))
            return (
                f"Error: File extension '{target_path.suffix}' is not allowed. "
                f"Permitted extensions: {allowed}"
            )

        # Apply the patch
        with open(target_path, "w", encoding="utf-8") as f:
            f.write(new_content)

        return f"Successfully applied patch to '{file_path}'."

    except Exception as e:
        return f"Error applying patch to '{file_path}': {e!s}"


PATCH_TOOL = {
    "type": "function",
    "function": {
        "name": "apply_code_patch",
        "description": (
            "Applies a verified remediation code patch to an IaC or config file. "
            "Only .tf, .bicep, .json, .yaml, and .yml files inside the repository may be modified."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Relative path to target file, e.g., 'test_infrastructure.tf'.",
                },
                "new_content": {
                    "type": "string",
                    "description": "The full updated file content incorporating the security fix.",
                },
            },
            "required": ["file_path", "new_content"],
        },
    },
}
