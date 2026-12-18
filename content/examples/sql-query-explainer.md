## Input: sql_dialect
MySQL 8.0

## Input: query
SELECT c.customer_id,
       c.email,
       (SELECT COUNT(*) FROM orders o
         WHERE o.customer_id = c.customer_id
           AND YEAR(o.created_at) = 2027) AS orders_2027,
       (SELECT SUM(o.total) FROM orders o
         WHERE o.customer_id = c.customer_id
           AND YEAR(o.created_at) = 2027) AS spend_2027,
       (SELECT MAX(o.created_at) FROM orders o
         WHERE o.customer_id = c.customer_id) AS last_order_at
FROM customers c
WHERE c.status = 'active'
  AND c.email LIKE '%@%'
ORDER BY spend_2027 DESC
LIMIT 50;

## Output
### 1. What the query does
1. Takes every row in `customers` where `status = 'active'` and the email contains an `@`.
2. For each of those customers, runs three separate subqueries against `orders`:
   - counts their orders placed in 2027,
   - sums the `total` of their 2027 orders,
   - finds the date of their most recent order ever (any year).
3. Sorts all active customers by 2027 spend, highest first. Customers with no 2027 orders get `NULL` spend, and MySQL sorts `NULL` last in descending order.
4. Returns the top 50: your 50 biggest spenders this year, with order count and last order date.

### 2. Likely performance problems
- **Three correlated subqueries per customer (N+1 pattern).** If 200,000 customers are active, MySQL runs up to 600,000 lookups into `orders`, and must do so for every active customer before it can sort and keep 50.
- **`YEAR(o.created_at) = 2027` can't use an index on `created_at`.** Wrapping the column in a function forces MySQL to read each of a customer's orders and compute the year, instead of seeking to a date range.
- **Sort on a computed column.** `spend_2027` only exists after all subqueries run, so there's no index shortcut: MySQL computes everything, writes it to a temporary table and filesorts it, just to return 50 rows.
- **`c.email LIKE '%@%'` is a full scan condition.** A leading wildcard can't use an index. It's also almost certainly redundant if emails are validated on sign-up.
- **Missing indexes (likely).** Without an index on `orders (customer_id, created_at)`, each subquery may scan many rows; without one on `customers (status)`, the outer query scans the full table.

### 3. Optimized version
Aggregate 2027 orders once, find the top 50, then fetch the last order date only for those 50.

```sql
WITH spend AS (
  SELECT o.customer_id,
         COUNT(*)     AS orders_2027,
         SUM(o.total) AS spend_2027
  FROM orders o
  WHERE o.created_at >= '2027-01-01'
    AND o.created_at <  '2028-01-01'        -- sargable date range
  GROUP BY o.customer_id
),
top50 AS (
  SELECT c.customer_id, c.email, s.orders_2027, s.spend_2027
  FROM spend s
  JOIN customers c ON c.customer_id = s.customer_id
  WHERE c.status = 'active'
  ORDER BY s.spend_2027 DESC
  LIMIT 50
)
SELECT t.customer_id,
       t.email,
       t.orders_2027,
       t.spend_2027,
       (SELECT MAX(o.created_at) FROM orders o
         WHERE o.customer_id = t.customer_id) AS last_order_at  -- runs 50 times, not once per active customer
FROM top50 t
ORDER BY t.spend_2027 DESC;
```

**Indexes it relies on**
```sql
CREATE INDEX idx_orders_created_customer_total
  ON orders (created_at, customer_id, total);   -- covering index for the 2027 range scan
CREATE INDEX idx_orders_customer_created
  ON orders (customer_id, created_at);          -- MAX(created_at) per customer is a single index lookup
-- customers.customer_id is assumed to be the primary key.
```

**Behaviour differences to check**
- The original could return active customers with **no** 2027 orders if fewer than 50 customers had spend (they'd appear with `NULL` spend). The new version only returns customers with 2027 orders. If you need the old behaviour, `LEFT JOIN` from `customers` instead, at some cost.
- I dropped `email LIKE '%@%'`. Keep it if you really have malformed emails, but apply it in `top50`, where it only touches matched rows.

**How to confirm the gain:** run both with `EXPLAIN ANALYZE`. The original should show a dependent subquery executed once per active customer; the new one should show a single range scan on `idx_orders_created_customer_total` and 50 index lookups for `last_order_at`.
