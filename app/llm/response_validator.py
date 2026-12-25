from typing import TypeVar

from pydantic import BaseModel
from openai.types.responses import ParsedResponse

from app.core.exceptions import (
    LLMInvalidResponseError,
    LLMRefusalError,
    LLMIncompleteResponseError
)


T = TypeVar("T", bound=BaseModel)


def validate_structured_response(
    response: ParsedResponse[T]
) -> T:

    if response.status == "incomplete":

        raise LLMIncompleteResponseError(
            "The LLM response was incomplete."
        )

    if response.status != "completed":

        raise LLMInvalidResponseError(
            "The LLM did not complete successfully."
        )

    for output in response.output:

        if output.type != "message":
            continue

        for content in output.content:

            if content.type == "refusal":

                raise LLMRefusalError(
                    "The LLM refused to process the request."
                )

    analysis = response.output_parsed

    if analysis is None:

        raise LLMInvalidResponseError(
            "The LLM did not return a usable structured response."
        )

    return analysis