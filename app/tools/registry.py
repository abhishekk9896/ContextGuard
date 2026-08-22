from app.tools.repository import read_file_content
from app.tools.git_history import get_git_log
from app.tools.git_diff import get_git_diff
from app.tools.search import search_repository, SEARCH_TOOL
from app.tools.environment import get_environment_context, ENVIRONMENT_TOOL
from app.tools.scanner import run_security_scan, SCANNER_TOOL
from app.tools.patcher import apply_code_patch, PATCH_TOOL

TOOL_REGISTRY = {
    "read_file": read_file_content,
    "get_git_log": get_git_log,
    "get_git_diff": get_git_diff,
    "search_repository": search_repository,
    "get_environment_context": get_environment_context,
    "run_security_scan": run_security_scan,
    "apply_code_patch": apply_code_patch,
}