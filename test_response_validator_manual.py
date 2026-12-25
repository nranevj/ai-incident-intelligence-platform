from types import SimpleNamespace

from app.core.exceptions import LLMError
from app.llm.response_validator import validate_structured_response
from app.schemas.incident import IncidentAnalysisResponse


valid_analysis = IncidentAnalysisResponse(
    incident_type="SYNC_FAILURE",
    severity="UNKNOWN",
    summary="Synchronization failed.",
    probable_root_cause="External API rate limiting.",
    affected_component="external-api",
    evidence=["HTTP 429 Too Many Requests"],
    recommendations=["Investigate API rate limits."]
)


responses = {

    "Valid response": SimpleNamespace(
        status="completed",
        output=[],
        output_parsed=valid_analysis
    ),

    "Incomplete response": SimpleNamespace(
        status="incomplete",
        output=[],
        output_parsed=None
    ),

    "Failed response": SimpleNamespace(
        status="failed",
        output=[],
        output_parsed=None
    ),

    "Missing parsed output": SimpleNamespace(
        status="completed",
        output=[],
        output_parsed=None
    ),

    "Model refusal": SimpleNamespace(
        status="completed",
        output=[
            SimpleNamespace(
                type="message",
                content=[
                    SimpleNamespace(
                        type="refusal",
                        refusal="Unable to process request."
                    )
                ]
            )
        ],
        output_parsed=None
    )
}


for scenario, response in responses.items():

    try:
        result = validate_structured_response(response)

        print(
            f"{scenario} -> {type(result).__name__}"
        )

    except LLMError as exc:

        print(
            f"{scenario} -> {type(exc).__name__}"
        )