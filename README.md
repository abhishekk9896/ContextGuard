# ContextGuard 🛡️

**ContextGuard** is an autonomous Infrastructure-as-Code (IaC) DevSecOps agent built to analyze, detect, and remediate security misconfigurations in modern cloud infrastructure deployments.

By inspecting Terraform scripts, CloudFormation templates, Kubernetes manifests, and Dockerfiles before they reach production, ContextGuard ensures your cloud architecture remains secure, compliant, and cost-optimized without slowing down developer velocity.

---

## 🌟 Core Features

* **Automated IaC Auditing:** Scans infrastructure definitions (HCL, YAML, JSON) for security risks like public S3 buckets, overly permissive IAM roles, exposed database ports, and unencrypted volumes.
* **Context-Aware Remediation:** Beyond identifying flaws, ContextGuard analyzes your project's architectural context to generate clean, non-breaking remediation patches and pull requests.
* **Ephemeral Sandboxed Execution:** Isolates static analysis, script parsing, and scanning tools inside secure, network-restricted containers to prevent unauthorized system access or arbitrary code execution.
* **Human-in-the-Loop Governance:** Provides clear diff previews and requires explicit developer approval before mutating configuration files or opening production pull requests.
* **Multi-Agent Interoperability:** Cryptographically authenticates incoming payloads from upstream agents (such as Scope Auditor) to seamlessly fit into multi-agent CI/CD workflows.

---

## 🏗️ How ContextGuard Works

```text
                  [ Infrastructure Manifests / Pull Request ]
                                      │
                                      ▼
                      ┌───────────────┴───────────────┐
                      │    1. Input Parsing & Clean   │
                      └───────────────┬───────────────┘
                                      │
                                      ▼
                      ┌───────────────┴───────────────┐
                      │  2. Sandboxed Scan & Analysis │
                      └───────────────┬───────────────┘
                                      │
                                      ▼
                      ┌───────────────┴───────────────┐
                      │ 3. Remediation & Diff Generation│
                      └───────────────┬───────────────┘
                                      │
                                      ▼
                      ┌───────────────┴───────────────┐
                      │   4. Human Approval Gate     │
                      └───────────────┬───────────────┘
                                      │
                                      ▼
                      [ Secure Remediation Patch / PR ]


## 🚀 Quick Start

### 1. Installation

Clone the repository and install the project in editable mode[cite: 1]:

```bash
git clone [https://github.com/abhishekk9896/ContextGuard.git](https://github.com/abhishekk9896/ContextGuard.git)
cd ContextGuard
pip install -e .
```[cite: 1]

### 2. Environment Setup

Configure short-lived task tokens and inter-agent secret keys[cite: 1]:

```bash
# Task-scoped read token for repository inspection
export GITHUB_READ_ONLY_TOKEN="your_scoped_read_token"

# Shared HMAC secret key for inter-agent payload verification
export AGENT_INTERCOMM_SECRET="your_shared_hmac_secret"
```[cite: 1]

### 3. Running an Audit

Audit the current IaC directory for security misconfigurations[cite: 1]:

```bash
context-guard scan --path ./terraform
```[cite: 1]

---

## 📋 CLI Usage Summary

| Flag | Short | Default | Description |
| :--- | :--- | :--- | :--- |
| `--path` | `-p` | `.` | Directory path containing IaC files to scan |
| `--sandbox` | `-s` | `true` | Enforce isolated Docker execution container |
| `--auto-approve` | `-a` | `false` | Bypass HITL gate (intended for automated CI environments) |[cite: 1]

---

## 📂 Project Structure

```text
ContextGuard/
├── contextguard/
│   ├── sandbox/         # ASI05: Air-gapped container execution engine
│   ├── security/        # OWASP ASI & LLM Top 10 security guardrails
│   └── main.py          # Core LangGraph agent loop & CLI entrypoint
├── sample_iac/          # Target Terraform/K8s manifests for local testing
├── tests/               # Pytest red-teaming & security unit test suite
├── pyproject.toml       # Package definition & CLI scripts
└── README.md            # System documentation
```[cite: 1]

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.[cite: 1]                           