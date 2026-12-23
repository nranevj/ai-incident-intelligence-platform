import asyncio
from pathlib import Path

from app.core.config import get_settings
from app.llm.openai_client import create_openai_client
from app.llm.prompts import INCIDENT_ANALYSIS_SYSTEM_PROMPT
from app.schemas.incident import IncidentAnalysisResponse


async def main():
    settings = get_settings()

    log_file = (
        Path(__file__).resolve().parent
        / "data"
        / "sample_incident.log"
    )

    logs = log_file.read_text(encoding="utf-8")

    async with create_openai_client() as client:

        response = await client.responses.parse(
            model=settings.openai_model,
            input=[
                {
                    "role": "system", # defines behavior, responsibilities, and rules for the model
                    "content": INCIDENT_ANALYSIS_SYSTEM_PROMPT
                },
                {
                    "role": "user", # defines the input provided by the user, which is the application logs in this case
                    "content": logs
                }
            ],
            text_format=IncidentAnalysisResponse,
            max_output_tokens=1000,
            store=False
        )

        analysis = response.output_parsed

        if response.status != "completed" or analysis is None:
            raise RuntimeError(
                f"No usable analysis returned. "
                f"Response status: {response.status}"
            )

        print("Model:", response.model)

        print("\nIncident Analysis:")
        print(analysis.model_dump_json(indent=4))

        print("\nPython object type:")
        print(type(analysis))

        print("\nIndividual fields:")
        print("Incident type:", analysis.incident_type)
        print("Severity:", analysis.severity.value)
        print("Root cause:", analysis.probable_root_cause)

        if response.usage:
            print("\nToken Usage:")
            print("Input tokens:", response.usage.input_tokens)
            print("Output tokens:", response.usage.output_tokens)
            print("Total tokens:", response.usage.total_tokens)


if __name__ == "__main__":
    asyncio.run(main())