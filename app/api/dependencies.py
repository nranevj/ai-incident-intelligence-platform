from typing import Annotated

from fastapi import Depends, Request
from openai import AsyncOpenAI

from app.core.config import Settings, get_settings
from app.services.incident_service import IncidentAnalysisService


async def get_openai_client(
    request: Request
) -> AsyncOpenAI:

    return request.app.state.openai_client


async def get_incident_analysis_service(
    client: Annotated[
        AsyncOpenAI,
        Depends(get_openai_client)
    ],
    settings: Annotated[
        Settings,
        Depends(get_settings)
    ]
) -> IncidentAnalysisService:

    return IncidentAnalysisService(
        client=client,
        model=settings.openai_model
    )