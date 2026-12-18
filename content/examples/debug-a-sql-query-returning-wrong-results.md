## Input: sql_query
SELECT
  s.channel,
  COUNT(o.order_id) AS orders,
  SUM(o.order_total) AS revenue,
  SUM(r.refund_amount) AS refunds,
  SUM(o.order_total) - SUM(r.refund_amount) AS net_revenue
FROM orders o
JOIN order_items oi ON oi.order_id = o.order_id
JOIN sessions s ON s.session_id = o.session_id
LEFT JOIN refunds r ON r.order_id = o.order_id
WHERE o.created_at BETWEEN '2027-03-01' AND '2027-03-31'
  AND r.status = 'completed'
GROUP BY s.channel;

## Input: expected_vs_actual
Finance reports March 2027 at 3,150 orders and £412,300 net revenue. My query returns 1,026 orders in total across channels, and refunds look far too high compared with revenue. The "sales_team" channel doesn't appear at all, even though we know it had orders.

## Input: table_context
- orders: one row per order. order_id (PK), session_id (nullable: NULL for orders placed by the sales team by phone), order_total (incl. VAT, GBP), created_at (timestamptz, stored in UTC).
- order_items: one row per line item; order_id FK. About 2.7 items per order on average.
- sessions: one row per web session; session_id (PK), channel (e.g. paid_search, organic, email).
- refunds: one row per refund event; an order can have several partial refunds. status in ('pending', 'completed', 'failed').
- Finance reports months in UK time (Europe/London).

## Input: sql_dialect
PostgreSQL

## Output
### 1. Diagnosis
1. **`AND r.status = 'completed'` in WHERE (High).** Rows with no refund have `r.status` NULL, so they're filtered out. This turns the LEFT JOIN into an INNER JOIN: only refunded orders remain. That's why you see 1,026 instead of 3,150.
2. **`JOIN order_items` fans out every order (High).** order_items isn't used in the SELECT, but each order now appears once per line item (about 2.7 times). `COUNT(o.order_id)`, revenue and refunds are all multiplied.
3. **Multiple refunds per order (High).** Joining refunds at refund-event grain repeats an order once per partial refund, inflating revenue and the order count again. Together with issue 2, this is why refunds look too high relative to revenue.
4. **`JOIN sessions` drops sales team orders (High).** Phone orders have `session_id` NULL, so the inner join removes them; there is no "sales_team" row.
5. **`BETWEEN '2027-03-01' AND '2027-03-31'` (Med).** On a timestamp this means up to 31 March 00:00:00, so almost all of 31 March is missing.
6. **UTC vs UK time (Med).** created_at is UTC; finance uses Europe/London. Since BST starts on 28 March, orders placed 00:00–00:59 UK time on 1 April count as March in UTC, which can shift a small number of orders across the month boundary.
7. **NULL arithmetic (Med, appears after fixing 1).** `SUM(o.order_total) - SUM(r.refund_amount)` returns NULL for any channel with no refunds.

### 2. Corrected query
```sql
WITH refund_totals AS (                                   -- one row per order (fixes 3)
  SELECT order_id, SUM(refund_amount) AS refund_amount
  FROM refunds
  WHERE status = 'completed'                              -- filter moved here (fixes 1)
  GROUP BY order_id
)
SELECT
  COALESCE(s.channel, 'sales_team') AS channel,           -- label phone orders (fixes 4)
  COUNT(o.order_id) AS orders,
  SUM(o.order_total) AS revenue,
  COALESCE(SUM(rt.refund_amount), 0) AS refunds,          -- no NULLs (fixes 7)
  SUM(o.order_total) - COALESCE(SUM(rt.refund_amount), 0) AS net_revenue
FROM orders o
-- order_items join removed: not needed (fixes 2)
LEFT JOIN sessions s ON s.session_id = o.session_id      -- keep orders without a session (fixes 4)
LEFT JOIN refund_totals rt ON rt.order_id = o.order_id
WHERE o.created_at >= TIMESTAMP '2027-03-01' AT TIME ZONE 'Europe/London'  -- UK month (fixes 6)
  AND o.created_at <  TIMESTAMP '2027-04-01' AT TIME ZONE 'Europe/London'  -- half-open range (fixes 5)
GROUP BY 1;
```
Assumption: every NULL session_id is a sales team order. Proof query 3 checks this.

### 3. Proof queries
```sql
-- 1. Fan-out: rows per stage. Expect orders_only ≈ 3,150, with_items ≈ 2.7× that.
SELECT
  (SELECT COUNT(*) FROM orders o WHERE o.created_at >= '2027-03-01' AND o.created_at < '2027-04-01') AS orders_only,
  (SELECT COUNT(*) FROM orders o JOIN order_items oi USING (order_id)
     WHERE o.created_at >= '2027-03-01' AND o.created_at < '2027-04-01') AS with_items;
```
```sql
-- 2. Orders with more than one completed refund. Any rows confirm issue 3.
SELECT order_id, COUNT(*) FROM refunds
WHERE status = 'completed' GROUP BY order_id HAVING COUNT(*) > 1 LIMIT 20;
```
```sql
-- 3. Orders with no session: should be the sales team orders.
SELECT COUNT(*) FROM orders
WHERE session_id IS NULL
  AND created_at >= '2027-03-01' AND created_at < '2027-04-01';
```
```sql
-- 4. Reconcile: the corrected query's total should match finance (3,150 orders, £412,300).
SELECT SUM(orders), SUM(net_revenue) FROM ( /* corrected query */ ) q;
```
If proof 4 is still off by a few orders, compare UTC and UK boundaries to confirm issue 6.

### 4. What changed in the numbers
The old query only counted orders that had a refund, so most of March was missing. It also counted each of those orders once for every item in the basket and every partial refund, which is why refunds looked far too large. Phone orders from the sales team were dropped because they have no website session, and most of 31 March was cut off. The corrected query counts each order once, includes orders with and without refunds, keeps sales team orders, and uses the same UK-time month as finance.
