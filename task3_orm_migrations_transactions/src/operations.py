from src.database import SessionLocal
from src.models import Customer, Order


def create_customer(name, email):
    with SessionLocal.begin() as session:
        customer = Customer(
            name=name,
            email=email
        )

        session.add(customer)

    print(f"Customer created: {name}")


def get_customers():
    with SessionLocal() as session:
        customers = session.query(Customer).all()

        for customer in customers:
            print(
                customer.id,
                customer.name,
                customer.email
            )


def create_order(customer_id, amount):
    with SessionLocal.begin() as session:
        order = Order(
            customer_id=customer_id,
            amount=amount,
            status="pending"
        )

        session.add(order)

    print(f"Order created for customer ID: {customer_id}")

def place_order_with_rollback(customer_id, amount):
    try:
        with SessionLocal.begin() as session:

            order = Order(
                customer_id=customer_id,
                amount=amount,
                status="pending"
            )

            session.add(order)
            session.flush()

            print("Order inserted temporarily.")

            # Force an error to test rollback
            raise ValueError("Simulated payment failure!")

    except ValueError as error:
        print("Transaction failed:", error)
        print("ROLLBACK successful. Order was not saved.")


if __name__ == "__main__":
    place_order_with_rollback(1, 2500)