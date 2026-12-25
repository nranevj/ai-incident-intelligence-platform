from openai import (
    AsyncOpenAI,
    APIError,
    APIResponseValidationError
)
from pydantic import ValidationError

from app.core.exceptions import LLMInvalidResponseError
from app.llm.prompts import INCIDENT_ANALYSIS_SYSTEM_PROMPT
from app.llm.exception_translator import translate_openai_exception
from app.llm.response_validator import validate_structured_response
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

        except (ValidationError, APIResponseValidationError) as exc:
            raise LLMInvalidResponseError(
                "Unable to parse or validate the LLM response."
            ) from exc

        except APIError as exc:
            raise translate_openai_exception(exc) from exc

        return validate_structured_response(response)