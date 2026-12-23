import asyncio
from pathlib import Path

from app.core.config import get_settings
from app.llm.openai_client import create_openai_client
from app.services.incident_service import IncidentAnalysisService


async def main():

    settings = get_settings()

    log_file = (
        Path(__file__).resolve().parent
        / "data"
        / "sample_incident.log"
    )

    logs = log_file.read_text(encoding="utf-8")

    async with create_openai_client() as client:

        service = IncidentAnalysisService(
            client=client,
            model=settings.openai_model
        )

        analysis = await service.analyze(logs)

        print("Incident Analysis:")
        print(analysis.model_dump_json(indent=4))

        print("\nPython object type:")
        print(type(analysis))

        print("\nSeverity:")
        print(analysis.severity.value)


if __name__ == "__main__":
    asyncio.run(main())