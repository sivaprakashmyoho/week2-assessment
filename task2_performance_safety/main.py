
import psycopg2

# Connect to PostgreSQL database
def get_connection():
    return psycopg2.connect(
        host="localhost",
        database="week2_assessment",
        user="postgres",
        password="MyNewPass123",
        port="5432"
    )


# Fetch orders safely using a parameterized query
def get_orders(customer_id):
    conn = get_connection()

    try:
        cursor = conn.cursor()

        query = """
            SELECT id, customer_id, amount, status
            FROM performance_orders
            WHERE customer_id::text = %s
        """

        cursor.execute(query, (str(customer_id),))
        rows = cursor.fetchall()

        return rows

    finally:
        cursor.close()
        conn.close()


if __name__ == "__main__":
    print("Valid customer ID:")
    print(get_orders(500))

    print("\nSQL injection test:")
    print(get_orders("1 OR 1=1"))
