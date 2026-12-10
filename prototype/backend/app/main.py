"""Minimal CareBridge NG workflow prototype.

This API uses in-memory storage and synthetic demo identifiers only.
It is not suitable for real patient information or clinical use.
"""
from datetime import datetime, timezone
from enum import Enum
from typing import Optional
from uuid import uuid4

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, ConfigDict, Field, field_validator


app = FastAPI(
    title="CareBridge NG Prototype API",
    description=(
        "A non-clinical demonstration of care-request review and appointment "
        "coordination. Synthetic data only. Not for clinical use."
    ),
    version="0.1.0",
)


class RequestStatus(str, Enum):
    PENDING_REVIEW = "pending_review"
    ACCEPTED = "accepted"
    DECLINED = "declined"


class AppointmentStatus(str, Enum):
    SCHEDULED = "scheduled"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class ReviewDecision(str, Enum):
    ACCEPT = "accept"
    DECLINE = "decline"


class CareRequestCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    patient_ref: str = Field(pattern=r"^demo-patient-[a-z0-9-]+$", max_length=64)
    requested_service: str = Field(min_length=3, max_length=80)
    preferred_at: Optional[datetime] = None

    @field_validator("preferred_at")
    @classmethod
    def preferred_time_must_be_timezone_aware(cls, value):
        if value is not None and value.tzinfo is None:
            raise ValueError("preferred_at must include a timezone")
        return value


class CareRequest(BaseModel):
    id: str
    patient_ref: str
    requested_service: str
    preferred_at: Optional[datetime]
    status: RequestStatus
    created_at: datetime
    appointment_id: Optional[str] = None


class ReviewRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    provider_ref: str = Field(pattern=r"^demo-provider-[a-z0-9-]+$", max_length=64)
    decision: ReviewDecision
    scheduled_for: Optional[datetime] = None

    @field_validator("scheduled_for")
    @classmethod
    def scheduled_time_must_be_timezone_aware(cls, value):
        if value is not None and value.tzinfo is None:
            raise ValueError("scheduled_for must include a timezone")
        return value


class AppointmentStatusUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    status: AppointmentStatus


class Appointment(BaseModel):
    id: str
    care_request_id: str
    patient_ref: str
    provider_ref: str
    scheduled_for: datetime
    status: AppointmentStatus
    created_at: datetime


class ReviewResult(BaseModel):
    care_request: CareRequest
    appointment: Optional[Appointment] = None


# In-memory stores are deliberately used for this first demonstration.
# All data is lost when the process restarts.
care_requests: dict[str, CareRequest] = {}
appointments: dict[str, Appointment] = {}


def reset_demo_store() -> None:
    """Reset in-memory data. Used by automated tests."""
    care_requests.clear()
    appointments.clear()


@app.get("/health", tags=["system"])
def health_check():
    return {"status": "ok", "mode": "synthetic_demo"}


@app.post(
    "/care-requests",
    response_model=CareRequest,
    status_code=status.HTTP_201_CREATED,
    tags=["care requests"],
)
def create_care_request(payload: CareRequestCreate):
    request_id = str(uuid4())
    care_request = CareRequest(
        id=request_id,
        patient_ref=payload.patient_ref,
        requested_service=payload.requested_service,
        preferred_at=payload.preferred_at,
        status=RequestStatus.PENDING_REVIEW,
        created_at=datetime.now(timezone.utc),
    )
    care_requests[request_id] = care_request
    return care_request


@app.get("/care-requests/{request_id}", response_model=CareRequest, tags=["care requests"])
def get_care_request(request_id: str):
    care_request = care_requests.get(request_id)
    if care_request is None:
        raise HTTPException(status_code=404, detail="Care request not found")
    return care_request


@app.post(
    "/care-requests/{request_id}/review",
    response_model=ReviewResult,
    tags=["care requests"],
)
def review_care_request(request_id: str, payload: ReviewRequest):
    care_request = care_requests.get(request_id)
    if care_request is None:
        raise HTTPException(status_code=404, detail="Care request not found")

    if care_request.status != RequestStatus.PENDING_REVIEW:
        raise HTTPException(
            status_code=409,
            detail="Only requests pending review can be reviewed",
        )

    if payload.decision == ReviewDecision.ACCEPT:
        if payload.scheduled_for is None:
            raise HTTPException(
                status_code=422,
                detail="scheduled_for is required when accepting a request",
            )
        if payload.scheduled_for <= datetime.now(timezone.utc):
            raise HTTPException(
                status_code=422,
                detail="scheduled_for must be in the future",
            )

        appointment = Appointment(
            id=str(uuid4()),
            care_request_id=care_request.id,
            patient_ref=care_request.patient_ref,
            provider_ref=payload.provider_ref,
            scheduled_for=payload.scheduled_for,
            status=AppointmentStatus.SCHEDULED,
            created_at=datetime.now(timezone.utc),
        )
        appointments[appointment.id] = appointment
        updated_request = care_request.model_copy(
            update={
                "status": RequestStatus.ACCEPTED,
                "appointment_id": appointment.id,
            }
        )
        care_requests[request_id] = updated_request
        return ReviewResult(care_request=updated_request, appointment=appointment)

    updated_request = care_request.model_copy(
        update={"status": RequestStatus.DECLINED}
    )
    care_requests[request_id] = updated_request
    return ReviewResult(care_request=updated_request)


@app.get("/appointments/{appointment_id}", response_model=Appointment, tags=["appointments"])
def get_appointment(appointment_id: str):
    appointment = appointments.get(appointment_id)
    if appointment is None:
        raise HTTPException(status_code=404, detail="Appointment not found")
    return appointment


@app.patch(
    "/appointments/{appointment_id}/status",
    response_model=Appointment,
    tags=["appointments"],
)
def update_appointment_status(
    appointment_id: str,
    payload: AppointmentStatusUpdate,
):
    appointment = appointments.get(appointment_id)
    if appointment is None:
        raise HTTPException(status_code=404, detail="Appointment not found")

    if appointment.status != AppointmentStatus.SCHEDULED:
        raise HTTPException(
            status_code=409,
            detail="Only scheduled appointments can change status",
        )

    updated_appointment = appointment.model_copy(
        update={"status": payload.status}
    )
    appointments[appointment_id] = updated_appointment
    return updated_appointment
