-- Task 2: Performance and Safety
-- Step 1: Create table with 200000 records

DROP TABLE IF EXISTS performance_orders;

CREATE TABLE performance_orders (
    id SERIAL PRIMARY KEY,
    customer_id INT NOT NULL,
    amount NUMERIC(10, 2) NOT NULL,
    status VARCHAR(20) NOT NULL
);

-- Generate 200000 records

INSERT INTO performance_orders (
    customer_id,
    amount,
    status
)
SELECT
    (n % 10000) + 1,
    (n % 5000) + 100,
    CASE
        WHEN n % 2 = 0 THEN 'completed'
        ELSE 'pending'
    END
FROM generate_series(1, 200000) AS n;

-- Verify records

SELECT COUNT(*) AS total_records
FROM performance_orders;
-- Step 3: Create index on customer_id
CREATE INDEX idx_performance_orders_customer_id
ON performance_orders(customer_id);

-- Step 4: Analyze table statistics
ANALYZE performance_orders;

-- Step 5: Check performance after index
EXPLAIN ANALYZE
SELECT *
FROM performance_orders
WHERE customer_id = 500;