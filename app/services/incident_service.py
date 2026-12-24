from openai import AsyncOpenAI, APIError

from app.llm.prompts import INCIDENT_ANALYSIS_SYSTEM_PROMPT
from app.llm.exception_translator import translate_openai_exception
from app.schemas.incident import IncidentAnalysisResponse


class IncidentAnalysisService:

    def __init__(
        self,
        client: AsyncOpenAI,
        model: str
    ):
        self.client = client
        self.model = model

    async def analyze(
        self,
        logs: str
    ) -> IncidentAnalysisResponse:

        try:
            response = await self.client.responses.parse(
                model=self.model,
                input=[
                    {
                        "role": "system",
                        "content": INCIDENT_ANALYSIS_SYSTEM_PROMPT
                    },
                    {
                        "role": "user",
                        "content": logs
                    }
                ],
                text_format=IncidentAnalysisResponse,
                max_output_tokens=1000,
                store=False
            )

        except APIError as exc:
            raise translate_openai_exception(exc) from exc

        analysis = response.output_parsed

        if response.status != "completed" or analysis is None:
            raise RuntimeError(
                f"No usable incident analysis returned. "
                f"Response status: {response.status}"
            )

        return analysis