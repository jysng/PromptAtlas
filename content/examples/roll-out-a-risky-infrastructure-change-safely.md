## Input: change_description
Upgrade the production `ledger-db` RDS PostgreSQL instance from 13.14 to 16.4 using an RDS blue/green deployment, then switch over. Includes moving to a new parameter group (pg16-ledger) and updating the pgbouncer config to the new endpoint if needed.

## Input: environment_context
Production, AWS us-west-2, for Corvel Pay (B2B payouts). ledger-db is db.r6g.4xlarge Multi-AZ, 1.1 TB, ~2,800 writes/s at peak, ~350/s overnight. Writers: payouts-service and reconciliation-worker via pgbouncer. Read replica feeds the finance BI tool. PG13 reaches end of standard support in February. Staging upgrade was done on 21 Nov and passed the regression suite.

## Input: change_window
Saturday 14 December, 03:00–05:00 UTC (lowest traffic; payout batches paused 02:45–05:15)

## Output
*Execution notes pasted into the last step reported a successful switchover with a longer write pause and one worker issue. This report uses only those notes.*

### 1. Outcome
**Successful with issues.** ledger-db now runs 16.4. The write pause was 2 min 40 s against a planned 60 s, and reconciliation-worker needed a restart.

### 2. What happened vs. plan

| Step | Planned | Actual | Deviation |
|---|---|---|---|
| Pre-checks and snapshot | 03:00–03:15 | 03:00–03:12 | None |
| Green replication lag | Under 1 s | 0.4 s at 03:20 | None |
| Switchover | ~60 s write pause | 03:41:10–03:43:50 (2 min 40 s) | +100 s; a long-running query on blue |
| Writers reconnect | Automatic | reconciliation-worker kept stale connections | Manual restart at 03:52 |
| Post-change checks | 04:00 | 04:05, all passed | 5 min late |

### 3. Impact observed
- **Writes paused** 03:41:10–03:43:50 UTC. Payout batches were already paused, so no payouts were delayed.
- **reconciliation-worker** processed nothing from 03:44 to 03:52, then caught up by 04:01.
- **Finance BI tool:** [not recorded].

### 4. Follow-ups

| Action | Owner role | Due |
|---|---|---|
| Add "kill queries over 60 s before switchover" to the runbook | DBA | 10 Jan |
| Fix reconciliation-worker's pool so it reconnects after an endpoint switch | Backend tech lead | 20 Dec |
| Confirm the BI replica is on 16.4 | Data platform engineer | 16 Dec |
| Delete the blue environment after 24 h stable | DBA | 15 Dec |

### 5. Lessons for next time
- Check `pg_stat_activity` right before switchover; one query nearly tripled the pause.
- Rehearse reconnects for every writer in staging, not only the main service.
- Pausing payout batches made the overrun harmless. Keep it as standard.
