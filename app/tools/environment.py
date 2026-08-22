import os
import json


def get_environment_context() -> str:
    """Retrieves deployment environment variables and cloud context metadata."""
    context = {
        "environment": os.getenv("DEPLOYMENT_ENV", "development"),
        "cloud_provider": os.getenv("CLOUD_PROVIDER", "Azure"),
        "compliance_scope": os.getenv("COMPLIANCE_SCOPE", "PCI-DSS-Internal"),
        "is_production": os.getenv("DEPLOYMENT_ENV", "development").lower() == "production"
    }
    return json.dumps(context, indent=2)


ENVIRONMENT_TOOL = {
    "type": "function",
    "function": {
        "name": "get_environment_context",
        "description": "Retrieves environment context (e.g. development vs production, compliance requirements, cloud provider) to assist in risk prioritization.",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": []
        }
    }
}