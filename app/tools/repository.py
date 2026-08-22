import os


def read_file_content(file_path: str) -> str:
    """Reads and returns the text content of a specified file path relative to the project root."""
    # Prevent directory traversal for safety
    normalized_path = os.path.normpath(file_path)
    if normalized_path.startswith("..") or os.path.isabs(normalized_path):
        return "Error: Access outside project directory is restricted."

    if not os.path.exists(normalized_path):
        return f"Error: File '{file_path}' not found."

    try:
        with open(normalized_path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"Error reading file '{file_path}': {str(e)}"


# Define the OpenAI Function Schema for Tool Calling
READ_FILE_TOOL = {
    "type": "function",
    "function": {
        "name": "read_file",
        "description": "Reads the text content of a repository file (e.g., IaC files, Dockerfiles, configs).",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Relative path to the file in the repository (e.g., 'app/main.py' or 'Dockerfile')."
                }
            },
            "required": ["file_path"]
        }
    }
}