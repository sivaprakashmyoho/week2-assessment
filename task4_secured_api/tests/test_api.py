
import hashlib
import hmac
import json

from src.main import API_KEY
from src.webhooks import WEBHOOK_SECRET


def test_create_customer_success(client):
    response = client.post(
        "/customers",
        headers={"X-API-Key": API_KEY},
        json={
            "name": "Arun Kumar",
            "email": "arun@example.com",
        },
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Arun Kumar"


def test_missing_api_key(client):
    response = client.get("/customers")

    assert response.status_code == 401


def test_wrong_api_key(client):
    response = client.get(
        "/customers",
        headers={"X-API-Key": "wrong_key"},
    )

    assert response.status_code == 403


def test_customer_not_found(client):
    response = client.get(
        "/customers/9999",
        headers={"X-API-Key": API_KEY},
    )

    assert response.status_code == 404


def test_duplicate_customer(client):
    headers = {"X-API-Key": API_KEY}

    customer = {
        "name": "Arun Kumar",
        "email": "duplicate@example.com",
    }

    first = client.post(
        "/customers",
        headers=headers,
        json=customer,
    )

    second = client.post(
        "/customers",
        headers=headers,
        json=customer,
    )

    assert first.status_code == 201
    assert second.status_code == 409


def test_validation_error(client):
    response = client.post(
        "/customers",
        headers={"X-API-Key": API_KEY},
        json={
            "name": "A",
            "email": "invalid-email",
        },
    )

    assert response.status_code == 422


def test_valid_webhook(client):
    body = json.dumps({
        "order_id": 101,
        "status": "completed",
        "amount": 2500,
    }).encode("utf-8")

    signature = hmac.new(
        WEBHOOK_SECRET.encode("utf-8"),
        body,
        hashlib.sha256,
    ).hexdigest()

    response = client.post(
        "/webhooks/order-events",
        content=body,
        headers={
            "X-Signature": signature,
            "Content-Type": "application/json",
        },
    )

    assert response.status_code == 200


def test_tampered_webhook(client):
    body = json.dumps({
        "order_id": 101,
        "status": "completed",
        "amount": 2500,
    }).encode("utf-8")

    signature = hmac.new(
        WEBHOOK_SECRET.encode("utf-8"),
        body,
        hashlib.sha256,
    ).hexdigest()

    response = client.post(
        "/webhooks/order-events",
        content=body,
        headers={
            "X-Signature": signature + "tampered",
            "Content-Type": "application/json",
        },
    )

    assert response.status_code == 401
