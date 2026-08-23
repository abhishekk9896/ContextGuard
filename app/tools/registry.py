from app.tools.environment import get_environment_context
from app.tools.git_diff import get_git_diff
from app.tools.git_history import get_git_log
from app.tools.patcher import apply_code_patch
from app.tools.repository import read_file_content
from app.tools.scanner import run_security_scan
from app.tools.search import search_repository

TOOL_REGISTRY = {
    "read_file": read_file_content,
    "get_git_log": get_git_log,
    "get_git_diff": get_git_diff,
    "search_repository": search_repository,
    "get_environment_context": get_environment_context,
    "run_security_scan": run_security_scan,
    "apply_code_patch": apply_code_patch,
}
