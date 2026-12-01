
from fastapi import Request

import os

from dotenv import load_dotenv
from fastapi import (
    Depends,
    FastAPI,
    Header,
    HTTPException,
    Query,
    Response,
    status,
)
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from src.database import Base, engine, get_db
from src.models import Customer
from src.schemas import (
    CustomerCreate,
    CustomerResponse,
    CustomerUpdate,
)
from src.oauth import router as oauth_router
from src.webhooks import router as webhook_router

load_dotenv()

API_KEY = os.getenv("API_KEY")

if not API_KEY:
    raise ValueError("API_KEY is missing from .env")

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Task 4 - Secured Customer API")

app.include_router(webhook_router)
app.include_router(oauth_router)


# API Key Authentication
def verify_api_key(
    x_api_key: str | None = Header(
        default=None,
        alias="X-API-Key"
    )
):
    if not x_api_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="API key missing",
        )

    if x_api_key != API_KEY:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Invalid API key",
        )


# Home endpoint
@app.get("/")
def home():
    return {"message": "Secured Customer API is running"}


# Create Customer
@app.post(
    "/customers",
    response_model=CustomerResponse,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(verify_api_key)],
)
def create_customer(
    customer_data: CustomerCreate,
    db: Session = Depends(get_db),
):
    existing = db.query(Customer).filter(
        Customer.email == customer_data.email
    ).first()

    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Customer email already exists",
        )

    customer = Customer(
        name=customer_data.name,
        email=customer_data.email,
    )

    db.add(customer)

    try:
        db.commit()
        db.refresh(customer)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Customer email already exists",
        )

    return customer


# Get Customers - Page and Offset Pagination

@app.get(
    "/customers",
    response_model=list[CustomerResponse],
    dependencies=[Depends(verify_api_key)],
)
def get_customers(
    response: Response,
    page: int = Query(default=1, ge=1),
    per_page: int = Query(default=5, ge=1, le=100),
    limit: int | None = Query(default=None, ge=1, le=100),
    offset: int | None = Query(default=None, ge=0),
    db: Session = Depends(get_db),
):
    effective_limit = limit if limit is not None else per_page

    effective_offset = (
        offset if offset is not None
        else (page - 1) * per_page
    )

    response.headers["X-RateLimit-Remaining"] = "10"

    return (
        db.query(Customer)
        .order_by(Customer.id)
        .offset(effective_offset)
        .limit(effective_limit)
        .all()
    )



# Get Customer by ID
@app.get(
    "/customers/{customer_id}",
    response_model=CustomerResponse,
    dependencies=[Depends(verify_api_key)],
)
def get_customer(
    customer_id: int,
    db: Session = Depends(get_db),
):
    customer = db.query(Customer).filter(
        Customer.id == customer_id
    ).first()

    if not customer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Customer not found",
        )

    return customer


# Update Customer
@app.put(
    "/customers/{customer_id}",
    response_model=CustomerResponse,
    dependencies=[Depends(verify_api_key)],
)
def update_customer(
    customer_id: int,
    customer_data: CustomerUpdate,
    db: Session = Depends(get_db),
):
    customer = db.query(Customer).filter(
        Customer.id == customer_id
    ).first()

    if not customer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Customer not found",
        )

    duplicate = db.query(Customer).filter(
        Customer.email == customer_data.email,
        Customer.id != customer_id,
    ).first()

    if duplicate:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Customer email already exists",
        )

    customer.name = customer_data.name
    customer.email = customer_data.email

    try:
        db.commit()
        db.refresh(customer)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Customer email already exists",
        )

    return customer


# Delete Customer
@app.delete(
    "/customers/{customer_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(verify_api_key)],
)
def delete_customer(
    customer_id: int,
    db: Session = Depends(get_db),
):
    customer = db.query(Customer).filter(
        Customer.id == customer_id
    ).first()

    if not customer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Customer not found",
        )

    db.delete(customer)
    db.commit()

    return Response(status_code=status.HTTP_204_NO_CONTENT)
