
import hashlib
import hmac
import os

from dotenv import load_dotenv
from fastapi import APIRouter, Header, HTTPException, Request
from pydantic import BaseModel

load_dotenv()

WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET")

router = APIRouter()


class OrderEvent(BaseModel):
    order_id: int
    status: str
    amount: float


@router.post("/webhooks/order-events")
async def receive_order_event(
    event: OrderEvent,
    request: Request,
    x_signature: str | None = Header(default=None, alias="X-Signature"),
):
    if not x_signature:
        raise HTTPException(
            status_code=401,
            detail="Webhook signature missing",
        )

    if not WEBHOOK_SECRET:
        raise HTTPException(
            status_code=500,
            detail="Webhook secret is not configured",
        )

    body = await request.body()

    expected_signature = hmac.new(
        WEBHOOK_SECRET.encode("utf-8"),
        body,
        hashlib.sha256,
    ).hexdigest()

    if not hmac.compare_digest(expected_signature, x_signature):
        raise HTTPException(
            status_code=401,
            detail="Invalid webhook signature",
        )

    return {
        "message": "Webhook received successfully"
    }
