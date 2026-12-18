## Input: current_schema
CREATE TABLE payments (
  id            BIGSERIAL PRIMARY KEY,
  invoice_id    BIGINT NOT NULL REFERENCES invoices(id),
  amount_cents  INTEGER NOT NULL,
  currency      CHAR(3) NOT NULL,
  status        TEXT NOT NULL,
  created_at    TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX payments_invoice_id_idx ON payments (invoice_id);

## Input: desired_change
amount_cents is a 32-bit INTEGER, so the maximum is 2,147,483,647 cents ($21.47M). Enterprise invoices are getting close (largest so far is $19.2M). We need amounts stored as BIGINT before the Q2 contract renewals. Happy to use a new column name, amount_minor.

## Input: database_and_scale
PostgreSQL 14 on AWS RDS. payments: 180M rows, 70 GB including indexes. ~400 writes/sec at peak, mostly inserts plus status updates. One read replica used for reporting. Migrations run through Flyway in CI. App is deployed with Kubernetes rolling updates; old and new pods overlap for about 10 minutes.

## Output
### 1. Risk summary
- **Lock risk:** `ALTER COLUMN amount_cents TYPE BIGINT` would rewrite all 70 GB under an ACCESS EXCLUSIVE lock and block every read and write for the duration. The plan below never does that; its only exclusive locks are brief catalogue changes, each guarded by `lock_timeout`.
- **Data-loss risk:** low if the trigger is in place before the backfill starts. The main risk is dropping `amount_cents` while an old pod still reads it, so the drop is its own release.
- **Duration:** about 3 hours of backfill (180M rows ÷ 5,000 per batch = 36,000 batches at roughly 0.3 s each), plus three normal deploys spread over 1 to 2 weeks.

### 2. Phased plan

| Phase | Change | Exact SQL or code change | Locks / duration | Verify with | Rollback |
|---|---|---|---|---|---|
| 1. Expand | DB | `SET lock_timeout = '3s'; ALTER TABLE payments ADD COLUMN amount_minor BIGINT;` then create the sync trigger (below) | ACCESS EXCLUSIVE, milliseconds (no default, so no rewrite) | `\d payments` shows column and trigger | `DROP TRIGGER`; `DROP COLUMN amount_minor` |
| 2. Backfill | DB | Batched script (section 3) | Row locks per batch only | Checkpoint progress; null count trends to 0 | Stop script; harmless to leave |
| 3. Dual-write | App | Write both `amount_cents` and `amount_minor` on insert and update | None | New rows have both columns equal | Redeploy previous version |
| 4. Switch reads | App | Read `amount_minor`; keep dual writes | None | Verification queries return 0 | Redeploy phase 3 version |
| 5. Stop old writes | DB, then app | `ALTER TABLE payments ALTER COLUMN amount_cents DROP NOT NULL;` `DROP TRIGGER payments_sync_amount ON payments;` then deploy app that writes only `amount_minor` | ACCESS EXCLUSIVE, milliseconds | No writes to `amount_cents` in app logs | Re-add trigger; redeploy phase 4 |
| 6. Enforce NOT NULL | DB | `ADD CONSTRAINT amount_minor_nn CHECK (amount_minor IS NOT NULL) NOT VALID;` `VALIDATE CONSTRAINT amount_minor_nn;` `ALTER COLUMN amount_minor SET NOT NULL;` | VALIDATE takes SHARE UPDATE EXCLUSIVE (writes continue); SET NOT NULL skips the scan because the check is valid | `\d payments` | Drop constraint |
| 7. Contract | DB, alone | `ALTER TABLE payments DROP COLUMN amount_cents;` | ACCESS EXCLUSIVE, milliseconds (no rewrite). **Irreversible** | Go/no-go checklist | Restore from snapshot only |

Sync trigger for phase 1:

```sql
CREATE FUNCTION payments_sync_amount() RETURNS trigger AS $$
BEGIN
  NEW.amount_minor := NEW.amount_cents;
  RETURN NEW;
END $$ LANGUAGE plpgsql;

CREATE TRIGGER payments_sync_amount
  BEFORE INSERT OR UPDATE OF amount_cents ON payments
  FOR EACH ROW EXECUTE FUNCTION payments_sync_amount();
```

### 3. Backfill script

```python
import time
import psycopg

BATCH, SLEEP, MAX_LAG_S = 5000, 0.2, 5
JOB = "payments_amount_minor"

with psycopg.connect(DSN, autocommit=True) as conn:
    conn.execute("CREATE TABLE IF NOT EXISTS backfill_checkpoint (job text PRIMARY KEY, last_id bigint NOT NULL)")
    conn.execute("INSERT INTO backfill_checkpoint VALUES (%s, 0) ON CONFLICT DO NOTHING", (JOB,))
    last_id = conn.execute("SELECT last_id FROM backfill_checkpoint WHERE job = %s", (JOB,)).fetchone()[0]
    max_id = conn.execute("SELECT max(id) FROM payments").fetchone()[0]  # newer rows are covered by the trigger

    while last_id < max_id:
        upper = last_id + BATCH
        with conn.transaction():
            conn.execute(
                "UPDATE payments SET amount_minor = amount_cents "
                "WHERE id > %s AND id <= %s AND amount_minor IS NULL", (last_id, upper))
            conn.execute("UPDATE backfill_checkpoint SET last_id = %s WHERE job = %s", (upper, JOB))
        last_id = upper
        lag = conn.execute("SELECT COALESCE(EXTRACT(EPOCH FROM max(replay_lag)), 0) FROM pg_stat_replication").fetchone()[0]
        time.sleep(SLEEP if lag < MAX_LAG_S else 30)
```

Re-running resumes from `backfill_checkpoint`. Monitor `last_id / max_id`, the RDS `ReplicaLag` metric, and write latency; stop if p99 rises noticeably.

### 4. Verification queries

```sql
-- Run on the replica, or in id ranges on the primary
SELECT count(*) FROM payments WHERE amount_minor IS NULL;
SELECT count(*) FROM payments WHERE amount_minor IS DISTINCT FROM amount_cents;
SELECT sum(amount_cents::bigint) = sum(amount_minor) FROM payments WHERE created_at >= now() - interval '7 days';
```
All three must return 0, 0 and true before phase 4.

### 5. Engine-specific gotchas (PostgreSQL 14)
- `ALTER COLUMN ... TYPE` from INTEGER to BIGINT rewrites the table. Use the new column instead.
- `ADD COLUMN` with a volatile default rewrites the table; with no default it is instant.
- Every ACCESS EXCLUSIVE statement waits behind long queries and then blocks everything queued behind it. Always set `lock_timeout` and retry, and check the reporting replica is not holding back long transactions.
- If an index on `amount_minor` is ever needed, use `CREATE INDEX CONCURRENTLY` outside a transaction; Flyway needs that migration marked non-transactional.

### 6. Go/no-go checklist before phase 7
- [ ] Verification queries return 0, 0, true.
- [ ] Phase 5 app version has run for at least 7 days with no reads of `amount_cents` (search code and reporting SQL).
- [ ] Reporting queries on the replica moved to `amount_minor`.
- [ ] No old pods running (`kubectl get pods` shows only the phase 5 image).
- [ ] RDS snapshot taken in the last hour.
- [ ] Drop scheduled at low traffic with `lock_timeout` set, and nothing else in the release.
