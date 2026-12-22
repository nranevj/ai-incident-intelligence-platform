from enum import Enum
from pydantic import BaseModel, Field

class IncidentSeverity(str, Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"
    UNKNOWN = "UNKNOWN"


class IncidentAnalysisRequest(BaseModel):
    logs: str = Field(
        min_length=1,
        max_length=50000,
        description="Application logs to be analyzed for incident detection.",
    )

class IncidentAnalysisResponse(BaseModel):
    incident_type: str = Field(
        description="Category of incident detected in the logs."
    ) 
    severity: IncidentSeverity = Field(
        description="Severity level of the detected incident."
    )
    summary: str = Field(
        description="Brief summary of the incident detected."
    )
    probable_root_cause: str = Field(
        description="Probable root cause of the incident based on log analysis."
    )
    affected_component: str = Field(
        description="Component or service affected by the incident."
    )
    evidence: str = Field(
        description="Evidence or log snippets supporting the incident detection."
    )
    recommendations: str = Field(
        description="Recommended actions to mitigate or resolve the incident."
    )
    