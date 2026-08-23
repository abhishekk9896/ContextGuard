import json
import subprocess
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent


def run_security_scan(file_path: str | None = None) -> str:
    """Runs Checkov scanner on specified IaC file or entire repo and returns JSON summary of findings."""
    try:
        cmd = ["checkov", "-o", "json", "--compact"]

        if file_path:
            target = (PROJECT_ROOT / file_path).resolve()
            if not target.exists():
                return f"Error: Target file '{file_path}' does not exist for scanning."
            cmd.extend(["-f", str(target)])
        else:
            cmd.extend(["-d", str(PROJECT_ROOT)])

        result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)

        raw_output = result.stdout.strip()
        if not raw_output:
            return "No scan output returned by Checkov."

        scan_data = json.loads(raw_output)
        reports = scan_data if isinstance(scan_data, list) else [scan_data]

        failed_checks = []
        for report in reports:
            results = report.get("results", {})
            failed = results.get("failed_checks", [])
            for check in failed:
                failed_checks.append(
                    {
                        "check_id": check.get("check_id"),
                        "check_name": check.get("check_name"),
                        "file_path": check.get("file_path"),
                        "resource": check.get("resource"),
                    }
                )

        if not failed_checks:
            return "Security scan passed! No failed checks found."

        # Keep output compact (top 3 findings) so LLM doesn't hit token limits
        return json.dumps(
            {"total_failed": len(failed_checks), "top_findings": failed_checks[:3]},
            indent=2,
        )

    except json.JSONDecodeError:
        return "Scan output execution completed, but JSON parsing failed."
    except Exception as e:
        return f"Error running security scan: {e!s}"


SCANNER_TOOL = {
    "type": "function",
    "function": {
        "name": "run_security_scan",
        "description": "Executes Checkov static code analysis against IaC files (Bicep/Terraform) to discover vulnerabilities.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Optional relative path to target IaC file, e.g., 'test_infrastructure.tf'.",
                }
            },
            "required": [],
        },
    },
}
