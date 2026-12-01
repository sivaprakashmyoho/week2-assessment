
import os
import time

import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
TOKEN_URL = os.getenv(
    "TOKEN_URL",
    "http://127.0.0.1:8000/oauth/token"
)
CLIENT_ID = os.getenv("CLIENT_ID", "task4_client")
CLIENT_SECRET = os.getenv("CLIENT_SECRET", "task4_client_secret")

PAGE_SIZE = 5


def get_access_token():
    """Get an OAuth access token using client credentials."""

    response = requests.post(
        TOKEN_URL,
        data={
            "grant_type": "client_credentials",
            "client_id": CLIENT_ID,
            "client_secret": CLIENT_SECRET,
        },
        timeout=10,
    )

    response.raise_for_status()

    return response.json()["access_token"]


def fetch_all(url):
    """Fetch all records using offset pagination."""

    access_token = get_access_token()

    all_records = []
    offset = 0

    while True:
        headers = {
            "X-API-Key": API_KEY,
            "Authorization": f"Bearer {access_token}",
        }

        response = requests.get(
            url,
            params={
                "limit": PAGE_SIZE,
                "offset": offset,
            },
            headers=headers,
            timeout=10,
        )

        # Refresh the token if the server returns 401.
        if response.status_code == 401:
            access_token = get_access_token()

            headers["Authorization"] = f"Bearer {access_token}"

            response = requests.get(
                url,
                params={
                    "limit": PAGE_SIZE,
                    "offset": offset,
                },
                headers=headers,
                timeout=10,
            )

        response.raise_for_status()

        records = response.json()

        if not isinstance(records, list):
            raise ValueError("Expected a list of records from the API")

        all_records.extend(records)

        # Stop when the current page has fewer records than PAGE_SIZE.
        if len(records) < PAGE_SIZE:
            break

        offset += PAGE_SIZE

        # Respect the API rate limit.
        remaining = response.headers.get("X-RateLimit-Remaining")

        if remaining is not None and int(remaining) == 0:
            print("Rate limit reached. Waiting 1 second...")
            time.sleep(1)

    return all_records
