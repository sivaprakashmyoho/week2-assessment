-- 1. Create customers table

CREATE TABLE customers (
    id INT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    city VARCHAR(100) NOT NULL
);

-- 2. Create orders table

CREATE TABLE orders (
    id INT PRIMARY KEY,
    customer_id INT REFERENCES customers(id),
    amount NUMERIC(10, 2) NOT NULL,
    ordered_at DATE NOT NULL
);
-- 3. Create products table

CREATE TABLE products (
    id INT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    attrs JSONB
);

-- Query 1: Total sales per customer
-- Using JOIN, GROUP BY and HAVING

SELECT
    c.id,
    c.name,
    c.city,
    SUM(o.amount) AS total_sales
FROM customers c
INNER JOIN orders o
    ON c.id = o.customer_id
GROUP BY
    c.id,
    c.name,
    c.city
HAVING SUM(o.amount) > 1000
ORDER BY total_sales DESC;

SELECT
    c.id,
    c.name,
    c.city,
    o.id AS order_id
FROM customers c
LEFT JOIN orders o
    ON c.id = o.customer_id;

DELETE FROM orders
WHERE id = 107;
-- Query 3: Find the top customer per city
-- Using CTE and ROW_NUMBER()

WITH customer_sales AS (
    SELECT
        c.id,
        c.name,
        c.city,
        COALESCE(SUM(o.amount), 0) AS total_sales
    FROM customers c
    LEFT JOIN orders o
        ON c.id = o.customer_id
    GROUP BY c.id, c.name, c.city
),
ranked_customers AS (
    SELECT
        id,
        name,
        city,
        total_sales,
        ROW_NUMBER() OVER (
            PARTITION BY city
            ORDER BY total_sales DESC
        ) AS rank
    FROM customer_sales
)
SELECT
    id,
    name,
    city,
    total_sales
FROM ranked_customers
WHERE rank = 1
ORDER BY city;

-- Query 4: Rank orders and find previous order amount
-- Using ROW_NUMBER() and LAG()

SELECT
    id AS order_id,
    customer_id,
    amount,
    ordered_at,

    ROW_NUMBER() OVER (
        PARTITION BY customer_id
        ORDER BY amount DESC
    ) AS order_rank,

    LAG(amount) OVER (
        PARTITION BY customer_id
        ORDER BY ordered_at
    ) AS previous_order_amount

FROM orders
ORDER BY customer_id, ordered_at;

-- Query 5: Find Dell products using JSONB

SELECT
    id,
    name,
    attrs
FROM products
WHERE attrs @> '{"brand": "Dell"}';

SELECT
    (SELECT COUNT(*) FROM customers) AS total_customers,
    (SELECT COUNT(*) FROM orders) AS total_orders,
    (SELECT COUNT(*) FROM products) AS total_products;