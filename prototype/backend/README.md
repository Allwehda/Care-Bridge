# CareBridge NG Backend Prototype

A small FastAPI demonstration of a non-clinical care-request and appointment workflow.

## Current capabilities

- Submit a care request using a synthetic patient reference.
- Retrieve a care request.
- Review a request as a synthetic provider.
- Accept a request and create a scheduled appointment, or decline it.
- Retrieve an appointment.
- Mark a scheduled appointment as completed or cancelled.
- Explore the API through generated OpenAPI documentation.

## Requirements

- Python 3.11 or newer
- pip

## Run locally

From this directory:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs for the interactive API documentation.

## Run tests

```bash
pytest
```

## Example workflow

Create a request:

```bash
curl -X POST http://127.0.0.1:8000/care-requests \
  -H "Content-Type: application/json" \
  -d '{
    "patient_ref": "demo-patient-001",
    "requested_service": "general consultation"
  }'
```

Use the returned request ID to submit a review. The scheduled time must be in the future and include a timezone:

```bash
curl -X POST http://127.0.0.1:8000/care-requests/REQUEST_ID/review \
  -H "Content-Type: application/json" \
  -d '{
    "provider_ref": "demo-provider-001",
    "decision": "accept",
    "scheduled_for": "2030-04-15T10:00:00Z"
  }'
```

The response includes the updated request and the newly created appointment.

## Important limitations

- This is an educational proof of concept, not a production service.
- Storage is in memory and is cleared when the server restarts.
- There is no authentication, authorization, encryption layer, audit trail, or persistent database.
- Identifiers must use the documented synthetic demo prefixes.
- Do not enter real names, contact details, medical histories, symptoms, prescriptions, or any other personal or health information.
- The workflow does not perform triage, diagnosis, treatment recommendations, prescribing, or emergency response.
- It has not undergone clinical, security, privacy, or regulatory validation.

These limitations are intentional for this first vertical slice and must be addressed before any real-world use.
