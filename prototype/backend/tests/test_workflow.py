from datetime import datetime, timedelta, timezone

from fastapi.testclient import TestClient

from app.main import app, reset_demo_store


client = TestClient(app)


def setup_function():
    reset_demo_store()


def create_request():
    response = client.post(
        "/care-requests",
        json={
            "patient_ref": "demo-patient-001",
            "requested_service": "general consultation",
        },
    )
    assert response.status_code == 201
    return response.json()


def future_time():
    return (datetime.now(timezone.utc) + timedelta(days=2)).isoformat()


def test_health_endpoint_identifies_demo_mode():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "mode": "synthetic_demo"}


def test_create_care_request_starts_pending_review():
    response = client.post(
        "/care-requests",
        json={
            "patient_ref": "demo-patient-001",
            "requested_service": "general consultation",
        },
    )

    assert response.status_code == 201
    assert response.json()["status"] == "pending_review"
    assert response.json()["appointment_id"] is None


def test_rejects_non_demo_patient_reference():
    response = client.post(
        "/care-requests",
        json={
            "patient_ref": "real-person-123",
            "requested_service": "general consultation",
        },
    )
    assert response.status_code == 422


def test_accepting_request_creates_scheduled_appointment():
    request = create_request()

    response = client.post(
        f"/care-requests/{request['id']}/review",
        json={
            "provider_ref": "demo-provider-001",
            "decision": "accept",
            "scheduled_for": future_time(),
        },
    )

    assert response.status_code == 200
    body = response.json()
    assert body["care_request"]["status"] == "accepted"
    assert body["appointment"]["status"] == "scheduled"
    assert body["appointment"]["care_request_id"] == request["id"]


def test_acceptance_requires_a_scheduled_time():
    request = create_request()

    response = client.post(
        f"/care-requests/{request['id']}/review",
        json={
            "provider_ref": "demo-provider-001",
            "decision": "accept",
        },
    )

    assert response.status_code == 422


def test_declining_request_does_not_create_appointment():
    request = create_request()

    response = client.post(
        f"/care-requests/{request['id']}/review",
        json={
            "provider_ref": "demo-provider-001",
            "decision": "decline",
        },
    )

    assert response.status_code == 200
    assert response.json()["care_request"]["status"] == "declined"
    assert response.json()["appointment"] is None


def test_cannot_review_request_twice():
    request = create_request()
    payload = {
        "provider_ref": "demo-provider-001",
        "decision": "decline",
    }

    first = client.post(f"/care-requests/{request['id']}/review", json=payload)
    second = client.post(f"/care-requests/{request['id']}/review", json=payload)

    assert first.status_code == 200
    assert second.status_code == 409


def test_appointment_can_be_marked_completed():
    request = create_request()
    reviewed = client.post(
        f"/care-requests/{request['id']}/review",
        json={
            "provider_ref": "demo-provider-001",
            "decision": "accept",
            "scheduled_for": future_time(),
        },
    ).json()

    appointment_id = reviewed["appointment"]["id"]
    response = client.patch(
        f"/appointments/{appointment_id}/status",
        json={"status": "completed"},
    )

    assert response.status_code == 200
    assert response.json()["status"] == "completed"


def test_completed_appointment_cannot_be_changed_again():
    request = create_request()
    reviewed = client.post(
        f"/care-requests/{request['id']}/review",
        json={
            "provider_ref": "demo-provider-001",
            "decision": "accept",
            "scheduled_for": future_time(),
        },
    ).json()
    appointment_id = reviewed["appointment"]["id"]

    client.patch(
        f"/appointments/{appointment_id}/status",
        json={"status": "completed"},
    )
    second = client.patch(
        f"/appointments/{appointment_id}/status",
        json={"status": "cancelled"},
    )

    assert second.status_code == 409


def test_unknown_care_request_returns_404():
    response = client.get("/care-requests/not-a-real-id")
    assert response.status_code == 404
