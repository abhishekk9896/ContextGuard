# ContextGuard 🛡️

**ContextGuard** is an autonomous DevSecOps security agent designed to bridge the gap between static Infrastructure-as-Code (IaC) vulnerability scanning and deep contextual analysis. Built with FastAPI, Python, and LLM tool-calling capabilities, ContextGuard executes automated security scans, traces code lineage through Git history, evaluates environmental compliance constraints, and generates validated remediation patches.

---

## 🏗️ Architecture & Agentic Workflow

ContextGuard operates on an autonomous multi-turn reasoning loop equipped with dynamic tool calling and Pydantic output validation.

```text
               +----------------------------------+
               |        User / CI/CD Trigger      |
               +----------------------------------+
                                |
                                v
               +----------------------------------+
               |     ContextGuard Agent Loop      |
               |         (FastAPI Core)           |
               +----------------------------------+
                                |
     +--------------------------+--------------------------+
     |                          |                          |
     v                          v                          v
+------------------+   +------------------+   +------------------+
| Security Scanner |   | Repository Tools |   | Env & Remediation|
| (Checkov Scan)   |   | (Read, Git Log,  |   | (Env Context,    |
|                  |   | Diff, Search)    |   | Apply Patch)     |
+------------------+   +------------------+   +------------------+
     |                          |                          |
     +--------------------------+--------------------------+
                                |
                                v
               +----------------------------------+
               | Pydantic Validation & Reporting  |
               | (Structured Security Assessment) |
               +----------------------------------+
Agent Reasoning Flow
Trigger: A finding is submitted via the Web Dashboard or CI/CD Pipeline.

Scan & Locate: The agent triggers run_security_scan (Checkov) to detect IaC misconfigurations in Terraform (.tf) or Bicep (.bicep) files.

Contextual Inspection: The agent dynamically calls read_file, get_git_log, get_git_diff, and search_repository to trace who changed the code, when, and where similar patterns exist.

Environment Awareness: It calls get_environment_context to evaluate deployment scope (e.g., Development vs. Production, PCI-DSS compliance).

Remediation & Validation: The agent drafts an exact code fix, optionally invokes apply_code_patch, and formats the final output against a strict SecurityAssessment schema.

🛠️ Key Capabilities & Tool Suite
Dynamic Tool Registry: Centralized tool execution routing for strict execution bounds.

Repository Path Isolation: Built-in pathlib.Path root-boundary checks to prevent directory traversal vulnerabilities.

Structured Response Schema: Enforced Pydantic parsing ensuring zero hallucinated response structures.

Headless CI/CD & CLI Integration: Automated execution suitable for Pull Request gates.

Agent Senses (Tools)

run_security_scan: Programmatically executes Checkov and returns compact JSON findings.

read_file: Safely reads target file content within root boundary.

get_git_log & get_git_diff: Traces commit history, author metadata, and change diffs.

search_repository: Performs keyword and pattern searches across the codebase.

get_environment_context: Retrieves deployment tier and regulatory requirements.

apply_code_patch: Applies verified security fixes directly to source code.

💻 Tech Stack
Backend: Python 3.10+, FastAPI, Uvicorn

AI & Agentic Loop: OpenAI GPT-4o API / OpenRouter API (Tool Calling / Function Calling)

Data Validation: Pydantic v2

Security Scanner: Checkov Static Analysis Engine

Version Control & CI/CD: Git, GitHub Actions

Containerization: Docker

🚀 Quickstart Guide
1. Prerequisites & Installation
Clone the repository and set up a virtual environment:

Bash
git clone [https://github.com/abhishekk9896/ContextGuard.git](https://github.com/abhishekk9896/ContextGuard.git)
cd ContextGuard

python -m venv venv
# On Windows:
venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate

pip install -r requirements.txt checkov
2. Environment Configuration
Create a .env file in the root directory:

Code snippet
OPENAI_API_KEY=sk-proj-your-openai-key
DEPLOYMENT_ENV=production
CLOUD_PROVIDER=Azure
COMPLIANCE_SCOPE=PCI-DSS-Internal
3. Running the Application
Option A: Web Dashboard (FastAPI)

Bash
uvicorn app.main:app --reload
Navigate to http://127.0.0.1:8000 to interact with the security dashboard.

Option B: Headless CLI Mode

Bash
python run_cli.py "Run security scan on test_infrastructure.tf and assess public storage risk"
🔄 CI/CD Integration
ContextGuard includes a pre-configured GitHub Actions workflow (.github/workflows/contextguard.yml) that triggers on Pull Requests to main. It automatically scans modified infrastructure files, evaluates risk against project standards, and reports structured security findings directly within CI runs.

📦 Docker Deployment
Build and run ContextGuard using Docker:

Bash
docker build -t contextguard:latest .
docker run -d -p 8000:8000 --env-file .env contextguard:latest
🔮 Future Roadmap
Automated PR Creation: Enable the agent to open automated Pull Requests containing applied patch branches directly on GitHub.

Multi-Scanner Synthesis: Expand scanner integrations to support Trivy, Semgrep, and Kubeaudit alongside Checkov.

Graph-Based Code Mapping: Incorporate Dependency Graph parsing to evaluate cross-resource cascading risk.