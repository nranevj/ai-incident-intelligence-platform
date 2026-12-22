from pydantic import ValidationError

from app.schemas.incident import IncidentAnalysisRequest


# Test 1: Valid input
request = IncidentAnalysisRequest(
    logs="ERROR: Database connection failed"
)

print("Valid request:")
print(request.model_dump())


# Test 2: Invalid input
try:
    request = IncidentAnalysisRequest(logs="")

except ValidationError as error:
    print("\nValidation failed:")
    print(error)