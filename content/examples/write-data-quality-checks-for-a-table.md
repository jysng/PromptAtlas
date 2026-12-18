## Input: table_schema
finance.fct_payments (partitioned by DATE(created_at))
- payment_id STRING (primary key)
- invoice_id STRING (FK to finance.dim_invoices.invoice_id)
- customer_id STRING
- amount_gbp NUMERIC
- currency STRING (original charge currency: GBP, EUR, USD)
- status STRING (succeeded, failed, refunded)
- refunded_amount_gbp NUMERIC (0 unless refunded)
- created_at TIMESTAMP (payment attempt)
- paid_at TIMESTAMP (NULL unless succeeded or refunded)
- _loaded_at TIMESTAMP (load time)
Sample: pay_8f21, inv_30477, cus_1192, 240.00, GBP, succeeded, 0, 2027-03-02 09:14:03, 2027-03-02 09:14:05, 2027-03-02 10:00:41

## Input: table_purpose
Source for the finance revenue dashboard and month-end cash reconciliation. Loaded hourly in batches from the payment provider's API; each load pulls the last 3 days to catch status changes and merges on payment_id.

## Input: sql_dialect
BigQuery

## Input: known_issues
- In January a loader retry inserted duplicates instead of merging; revenue was overstated by £38k for two days.
- Some EUR payments arrived with currency NULL.
- The provider API was down for 5 hours once and nobody noticed until finance asked.

## Output
### 1. Grain statement
One row per payment attempt (payment_id), with its latest status.

### 2. Check table
| Check name | What it catches | Severity | Threshold | Owner role |
|---|---|---|---|---|
| unique_payment_id | Duplicate rows from failed merges | Block | 0 duplicates | Analytics engineer |
| not_null_required | Missing keys, amounts, status | Block | 0 rows | Analytics engineer |
| accepted_status | Unknown status values from API changes | Block | 0 rows | Analytics engineer |
| accepted_currency | NULL or unexpected currency | Warn | 0 rows | Analytics engineer |
| invoice_exists | Payments with no matching invoice | Warn | 0 rows older than 3 hours (assumption, tune after 2 weeks) | Analytics engineer |
| freshness | Loads stopped | Block | Latest load under 2 hours old | Data platform on-call |
| daily_volume | Missing or doubled loads | Warn | Yesterday outside 50–200% of trailing 28-day median (assumption, tune after 2 weeks) | Analytics engineer |
| amount_range | Zero, negative or implausible amounts | Warn | 0 < amount_gbp ≤ 50,000 (assumption, tune after 2 weeks) | Finance analyst |
| refund_logic | Refund amounts that don't match status | Block | 0 rows | Analytics engineer |
| paid_at_logic | paid_at missing, present on failures, or before created_at | Warn | 0 rows | Analytics engineer |

### 3. SQL
```sql
-- unique_payment_id: returns duplicated payment_ids
SELECT payment_id, COUNT(*) AS n FROM finance.fct_payments
GROUP BY payment_id HAVING n > 1;
```
```sql
-- not_null_required: returns rows missing required fields
SELECT payment_id FROM finance.fct_payments
WHERE payment_id IS NULL OR invoice_id IS NULL OR customer_id IS NULL
   OR amount_gbp IS NULL OR status IS NULL OR created_at IS NULL OR refunded_amount_gbp IS NULL;
```
```sql
-- accepted_status: returns unexpected status values
SELECT status, COUNT(*) AS n FROM finance.fct_payments
WHERE status NOT IN ('succeeded', 'failed', 'refunded') GROUP BY status;
```
```sql
-- accepted_currency: returns NULL or unexpected currencies
SELECT payment_id, currency FROM finance.fct_payments
WHERE currency IS NULL OR currency NOT IN ('GBP', 'EUR', 'USD');
```
```sql
-- invoice_exists: payments loaded over 3 hours ago with no invoice
SELECT p.payment_id, p.invoice_id FROM finance.fct_payments p
LEFT JOIN finance.dim_invoices i ON i.invoice_id = p.invoice_id
WHERE i.invoice_id IS NULL
  AND p._loaded_at < TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 3 HOUR);
```
```sql
-- freshness: returns a row if the latest load is over 2 hours old
SELECT MAX(_loaded_at) AS last_load FROM finance.fct_payments
HAVING MAX(_loaded_at) < TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 2 HOUR);
```
```sql
-- daily_volume: returns a row if yesterday's count is outside 50–200% of the 28-day median
WITH daily AS (
  SELECT DATE(created_at) AS d, COUNT(*) AS n FROM finance.fct_payments
  WHERE DATE(created_at) BETWEEN DATE_SUB(CURRENT_DATE(), INTERVAL 29 DAY)
                             AND DATE_SUB(CURRENT_DATE(), INTERVAL 1 DAY)
  GROUP BY d)
SELECT y.n AS yesterday, m.median_n FROM
  (SELECT n FROM daily WHERE d = DATE_SUB(CURRENT_DATE(), INTERVAL 1 DAY)) y,
  (SELECT APPROX_QUANTILES(n, 2)[OFFSET(1)] AS median_n FROM daily
   WHERE d < DATE_SUB(CURRENT_DATE(), INTERVAL 1 DAY)) m
WHERE y.n < 0.5 * m.median_n OR y.n > 2 * m.median_n;
```
```sql
-- amount_range: returns implausible amounts
SELECT payment_id, amount_gbp FROM finance.fct_payments
WHERE amount_gbp <= 0 OR amount_gbp > 50000;
```
```sql
-- refund_logic: refunds must be > 0 only when refunded, and never exceed the payment
SELECT payment_id, status, amount_gbp, refunded_amount_gbp FROM finance.fct_payments
WHERE (status = 'refunded' AND refunded_amount_gbp <= 0)
   OR (status != 'refunded' AND refunded_amount_gbp != 0)
   OR refunded_amount_gbp > amount_gbp;
```
```sql
-- paid_at_logic: paid_at set exactly when succeeded/refunded, and not before created_at
SELECT payment_id, status, created_at, paid_at FROM finance.fct_payments
WHERE (status IN ('succeeded', 'refunded') AND paid_at IS NULL)
   OR (status = 'failed' AND paid_at IS NOT NULL)
   OR paid_at < created_at;
```

### 4. Failure playbook
| Check | Likely cause | First thing to inspect | Who to notify |
|---|---|---|---|
| unique_payment_id | Loader retry inserted instead of merging | Duplicate rows' _loaded_at and the loader job log | Analytics engineer; finance if dashboard refreshed |
| freshness | Provider API down or job failure | Scheduler run history and API status | Data platform on-call; finance before 9am |
| daily_volume | Partial load or duplicate load | Hourly counts by _loaded_at for yesterday | Analytics engineer |
| accepted_currency | Provider omitting currency on EUR payments | Raw API payload for affected payment_ids | Analytics engineer, provider support |
| refund_logic | Partial refunds or status update lag | Provider record for the payment | Finance analyst |
| invoice_exists | Invoice table loading later than payments | dim_invoices load time | Analytics engineer |

### 5. Gaps
- **Reconciliation to the provider**: a daily total vs the provider's settlement report needs that report as a table.
- **Partial refunds**: if several partial refunds are possible, a refund event table would let us check the sum matches refunded_amount_gbp.
- **FX consistency**: checking amount_gbp against the original amount needs an original-currency amount column and an FX rate table.
