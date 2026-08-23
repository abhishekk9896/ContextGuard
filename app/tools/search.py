import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent


def search_repository(query: str, file_extension: str | None = None) -> str:
    """Searches files across the repository for a keyword or string pattern."""
    matches = []
    try:
        for root, _, files in os.walk(PROJECT_ROOT):
            # Exclude virtual envs, git, and build folders
            if any(
                ignored in root
                for ignored in ["venv", ".git", "__pycache__", ".pytest_cache"]
            ):
                continue

            for file in files:
                if file_extension and not file.endswith(file_extension):
                    continue

                full_path = Path(root) / file
                rel_path = full_path.relative_to(PROJECT_ROOT)

                try:
                    with open(full_path, "r", encoding="utf-8", errors="ignore") as f:
                        for line_num, line in enumerate(f, 1):
                            if query.lower() in line.lower():
                                matches.append(f"{rel_path}:{line_num}: {line.strip()}")
                except Exception:
                    continue

        if not matches:
            return f"No occurrences of '{query}' found in repository."

        return "\n".join(matches[:20])  # Limit results to 20 lines for token safety
    except Exception as e:
        return f"Error searching repository: {e!s}"


SEARCH_TOOL = {
    "type": "function",
    "function": {
        "name": "search_repository",
        "description": "Searches for a text query or parameter across repository files to locate usage pattern locations.",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "The search term or string to look for, e.g., 'publicAccess' or 'enable_https'.",
                },
                "file_extension": {
                    "type": "string",
                    "description": "Optional extension filter, e.g., '.tf' or '.bicep'.",
                },
            },
            "required": ["query"],
        },
    },
}
