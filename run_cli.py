import json
import sys

from app.agent.agent import run_contextguard_agent


def main():
    finding = (
        sys.argv[1]
        if len(sys.argv) > 1
        else "Run security scan on test_infrastructure.tf and assess risk."
    )
    print(f"\n🔍 ContextGuard investigating: '{finding}'\n")

    result = run_contextguard_agent(finding)

    print("=" * 60)
    print("CONTEXTGUARD ASSESSMENT REPORT")
    print("=" * 60)
    print(json.dumps(result, indent=2))
    print("=" * 60)


if __name__ == "__main__":
    main()
