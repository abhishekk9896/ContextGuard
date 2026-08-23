from typing import Literal

from pydantic import BaseModel, Field


class SecurityAssessment(BaseModel):
    severity: Literal["CRITICAL", "HIGH", "MEDIUM", "LOW"] = Field(
        ..., description="Severity level of the finding"
    )
    title: str = Field(..., description="Short title describing the finding")
    file_path: str = Field(..., description="Path to the file evaluated")
    summary: str = Field(..., description="Brief summary of the security risk")
    root_cause: str = Field(
        ..., description="Explanation of why the code is vulnerable"
    )
    git_context: str = Field(
        ..., description="Summary of recent commit history and author context"
    )
    remediation_patch: str = Field(
        ..., description="Corrected code snippet to resolve the issue"
    )
