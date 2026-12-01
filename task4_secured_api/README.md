
# Task 4 - Secured API with Integration Tests

## Project Overview

This project implements a secure Customer Management REST API using FastAPI, SQLAlchemy, and SQLite.

It includes API key authentication, OAuth client credentials, offset-based pagination, rate-limit handling, HMAC-SHA256 webhook verification, and automated integration tests.

## Technologies Used

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- OAuth 2.0 Client Credentials
- HMAC-SHA256
- Pytest
- Requests

## Project Structure

```text
task4_secured_api/
├── src/
│   ├── __init__.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── main.py
│   ├── oauth.py
│   ├── webhooks.py
│   └── client.py
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_api.py
│   └── test_client.py
├── .env
├── .env.example
├── .gitignore
├── generate_signature.py
├── requirements.txt
└── README.md
```

## Features

### 1. Customer Management API

| Method | Endpoint | Description |
|---|---|---|
| POST | `/customers` | Create customer |
| GET | `/customers` | Get customers with pagination |
| GET | `/customers/{id}` | Get customer by ID |
| PUT | `/customers/{id}` | Update customer |
| DELETE | `/customers/{id}` | Delete customer |

### 2. API Key Authentication

All customer management endpoints require the `X-API-Key` header.

- 401 - Missing API key
- 403 - Invalid API key

The API key is configured through the `.env` file.

### 3. OAuth Client Credentials

The project includes a mock OAuth token endpoint:

`POST /oauth/token`

It validates client credentials and generates an access token.

The API client refreshes its token and retries when it receives HTTP 401.

### 4. Pagination and Rate Limiting

The client fetches customer records using offset-based pagination.

It checks the `X-RateLimit-Remaining` response header and waits when the remaining limit reaches zero.

### 5. Secure Webhook

Endpoint:

`POST /webhooks/order-events`

The webhook verifies incoming requests using HMAC-SHA256 signatures.

Invalid or tampered signatures return HTTP 401.

## Installation and Setup

### 1. Create a virtual environment

```powershell
python -m venv venv
```

### 2. Activate the virtual environment

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Copy `.env.example` to `.env` and configure:

```env
API_KEY=your_api_key
WEBHOOK_SECRET=your_webhook_secret
DATABASE_URL=sqlite:///./customers.db
```

Keep `.env` private. Do not commit it to GitHub.

## Run the Application

```powershell
uvicorn src.main:app --reload
```

API documentation:

`http://127.0.0.1:8000/docs`

## Run the Client

With the API server running, open another terminal and execute:

```powershell
python -c "from src.client import fetch_all; print(fetch_all('http://127.0.0.1:8000/customers'))"
```

## Run Integration Tests

```powershell
python -m pytest -v
```

### Test Results

- Total tests: 10
- Passed: 10
- Failed: 0

All 10 tests passed, covering customer API operations, authentication, validation, webhook signatures, OAuth token refresh, and rate-limit handling.

## Learning Outcomes

- Building REST APIs using FastAPI
- Implementing API key authentication
- Understanding OAuth client credentials
- Implementing pagination
- Handling API rate limits
- Verifying HMAC-SHA256 signatures
- Writing integration tests using Pytest
- Working with SQLAlchemy and SQLite
