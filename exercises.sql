-- Course SQL practice: SELECT, WHERE, ORDER BY, LIMIT, and OFFSET
-- Run each SELECT separately in DBeaver, or run the whole file with psql.

-- 1. All administrators
SELECT email, full_name
FROM users
WHERE role = 'admin';

-- 2. Electronics under $50, cheapest first
SELECT name, price
FROM products
WHERE category = 'Electronics'
  AND price < 50
ORDER BY price ASC;

-- 3. Ten newest user accounts
SELECT email, created_at
FROM users
ORDER BY created_at DESC
LIMIT 10;

-- 4. Products whose names contain Keyboard, alphabetically
SELECT name, category, price
FROM products
WHERE name LIKE '%Keyboard%'
ORDER BY name ASC;

-- 5. User names beginning with A
SELECT full_name, email
FROM users
WHERE full_name LIKE 'A%';

-- 6. Five cheapest Furniture products
SELECT name, price
FROM products
WHERE category = 'Furniture'
ORDER BY price ASC
LIMIT 5;

-- 7. Products priced from $100 through $200, most expensive first
SELECT name, category, price
FROM products
WHERE price BETWEEN 100 AND 200
ORDER BY price DESC
LIMIT 10;

-- 8. Second page of expensive products: positions 6 through 10
SELECT name, price
FROM products
ORDER BY price DESC
LIMIT 5 OFFSET 5;

-- 9. Conceptual answer (not a query): orders.user_id should reference users.id.
-- users.id is a good primary key because it is unique, non-null, and stable.
