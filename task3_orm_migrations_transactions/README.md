# Task 3 - ORM, Migrations, Transactions and MongoDB

## 1. SQLAlchemy ORM
- Created Customer and Order models using SQLAlchemy ORM.
- Created `orm_customers` and `orm_orders` tables.
- Configured PostgreSQL database connection using environment variables.
- Implemented connection pooling.
- Defined primary keys, foreign keys, and relationships.
- Implemented customer and order creation and retrieval operations.

## 2. Alembic Database Migrations
- Initialized Alembic.
- Created migration scripts for Customer and Order tables.
- Applied database migrations using:

```bash
alembic upgrade head
```

## 3. Database Transactions
- Implemented transaction management using `SessionLocal.begin()`.
- Created customer and order operations.
- Implemented rollback handling for failed transactions.
- Simulated a payment failure to verify rollback behavior.
- Verified that failed transactions do not save the order.

## 4. MongoDB Order Events
- Implemented MongoDB order event storage.
- Inserted 5 sample order events.
- Used MongoDB aggregation to group orders by status.
- Calculated total order counts and amounts for each status.

## 5. Technologies Used
- Python
- PostgreSQL
- SQLAlchemy
- Alembic
- MongoDB
- PyMongo
- python-dotenv

## 6. Project Structure

```text
task3_orm_migrations_transactions/
│
├── alembic/
│   └── versions/
├── src/
│   ├── database.py
│   ├── models.py
│   ├── operations.py
│   └── mongo_events.py
├── tests/
├── screenshots/
├── .env
├── .gitignore
├── alembic.ini
├── requirements.txt
├── test_connection.py
└── README.md
```

## 7. Configuration

Create a `.env` file and configure the required database connection variables:

```env
DATABASE_URL=your_postgresql_connection_url
MONGO_URI=your_mongodb_connection_url
```

Use your actual MongoDB variable name if it differs from `MONGO_URI`.

## 8. Installation and Execution

Install dependencies:

```bash
pip install -r requirements.txt
```

Apply database migrations:

```bash
alembic upgrade head
```

Run database operations:

```bash
python -m src.operations
```

Run MongoDB order event processing:

```bash
python -m src.mongo_events
```

## 9. Expected MongoDB Output

```text
Inserted order events: 5

Order Aggregation Results:
Status: cancelled | Total Orders: 1 | Total Amount: 1200
Status: completed | Total Orders: 3 | Total Amount: 5800
Status: pending | Total Orders: 1 | Total Amount: 3000
```
