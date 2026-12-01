
import os
import secrets
from urllib.parse import parse_qs

from dotenv import load_dotenv
from fastapi import APIRouter, HTTPException, Request

load_dotenv()

CLIENT_ID = os.getenv("CLIENT_ID", "task4_client")
CLIENT_SECRET = os.getenv(
    "CLIENT_SECRET",
    "task4_client_secret"
)

router = APIRouter()


@router.post("/oauth/token")
async def create_access_token(request: Request):
    body = await request.body()
    form_data = parse_qs(body.decode("utf-8"))

    client_id = form_data.get("client_id", [""])[0]
    client_secret = form_data.get("client_secret", [""])[0]
    grant_type = form_data.get("grant_type", [""])[0]

    if grant_type != "client_credentials":
        raise HTTPException(
            status_code=400,
            detail="Unsupported grant type",
        )

    if client_id != CLIENT_ID or client_secret != CLIENT_SECRET:
        raise HTTPException(
            status_code=401,
            detail="Invalid client credentials",
        )

    return {
        "access_token": secrets.token_urlsafe(32),
        "token_type": "bearer",
        "expires_in": 3600,
    }
