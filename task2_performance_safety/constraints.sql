
-- Task 2: Database Constraints

DROP TABLE IF EXISTS constraint_orders;
DROP TABLE IF EXISTS constraint_customers;

-- Create parent table
CREATE TABLE constraint_customers (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE
);

-- Create child table
CREATE TABLE constraint_orders (
    id SERIAL PRIMARY KEY,
    customer_id INT NOT NULL,
    amount NUMERIC(10,2) NOT NULL,
    status VARCHAR(20),

    CONSTRAINT fk_customer
        FOREIGN KEY (customer_id)
        REFERENCES constraint_customers(id),

    CONSTRAINT chk_amount
        CHECK (amount > 0)
);

-- Insert valid sample data
INSERT INTO constraint_customers (name)
VALUES ('Arun'), ('Priya');

INSERT INTO constraint_orders (customer_id, amount, status)
VALUES (1, 500, 'completed');

-- Verify valid records
SELECT * FROM constraint_customers;
SELECT * FROM constraint_orders;
