from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.dependencies import get_incident_analysis_service
from app.schemas.incident import (
    IncidentAnalysisRequest,
    IncidentAnalysisResponse
)
from app.services.incident_service import IncidentAnalysisService


router = APIRouter(
    prefix="/api/v1/incidents",
    tags=["Incidents"]
)


@router.post(
    "/analyze",
    response_model=IncidentAnalysisResponse,
    summary="Analyze application logs",
    description="Analyze application logs using AI to identify "
                "probable root causes and recommendations."
)
async def analyze_incident(
    request: IncidentAnalysisRequest,
    service: Annotated[
        IncidentAnalysisService,
        Depends(get_incident_analysis_service)
    ]
) -> IncidentAnalysisResponse:

    return await service.analyze(request.logs)