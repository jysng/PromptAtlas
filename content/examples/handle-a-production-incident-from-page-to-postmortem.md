## Input: alert_details
PagerDuty 14:06 UTC: "CheckoutLatencyP95 > 2s for 5m" on checkout-api (prod-us-east). Also seeing "OrdersDBCPU > 90%". Grafana shows checkout success rate dropping from 99.6% to ~82%. Started around 13:58.

## Input: service_context
checkout-api (Kotlin, Kubernetes, 30 pods) for Saltmarsh Outfitters' web and app store. Postgres orders-db (primary + 2 read replicas). Deploys via Argo CD; last deploy 13:52 UTC, release 2026.12.08-3, which added "recently viewed items" to the order confirmation query. Runbooks: wiki/checkout. Dashboards: "Checkout overview", "orders-db".

## Input: incident_notes
14:06 page, on-call ack 14:08
14:11 orders-db CPU 97%, top query is the new confirmation query, seq scan on order_items (no index on customer_id + created_at)
14:13 IC declared SEV2, comms lead assigned
14:15 decided rollback over adding index live (index build on 380M rows too slow)
14:19 Argo rollback to 2026.12.08-2 started
14:24 rollback complete, DB CPU falling
14:29 checkout success 99.4%, p95 410ms
14:45 resolved
Impact: 13:58–14:27 (29 min), ~6,200 failed checkouts, est. $310k GMV delayed (roughly half retried successfully per data team)
Staging DB has 2M order_items rows, so the query was fast in staging. Release had no query plan review. No alert on DB CPU routed to page until 14:06 (alert has 10m for:). Canary was skipped for this release because "UI-only change" label.

## Output
*The postmortem from step 3 had six action items. One, "Improve canary process", was too vague to ticket and is rewritten below as ticket 4.*

### Ticket 1
**Title:** Add composite index on order_items (customer_id, created_at)
**Context:** INC-[id] was caused by a sequential scan on order_items (380M rows) from the new confirmation query, causing 29 minutes of failed checkouts. The feature can't be re-enabled until this index exists.
**Acceptance criteria:**
- [ ] Index built with `CREATE INDEX CONCURRENTLY` on prod during low traffic, without blocking writes
- [ ] `EXPLAIN` of the confirmation query on prod shows an index scan and under 20 ms
- [ ] Release 2026.12.08-3 redeployed behind a flag with DB CPU below 60% at peak
**Priority and due:** P1, +1 week
**Labels:** INC-[id], prevent

### Ticket 2
**Title:** Require query plan review for releases that add or change SQL
**Context:** INC-[id]'s release added a query that was never checked against production-scale data. A plan review would have shown the sequential scan before merge.
**Acceptance criteria:**
- [ ] The PR template has a "New or changed queries" section with `EXPLAIN` output
- [ ] A CI check flags PRs that touch repository or SQL files without that section filled in
- [ ] The review guideline is documented in wiki/checkout
**Priority and due:** P2, +2 weeks
**Labels:** INC-[id], process

### Ticket 3
**Title:** Page on orders-db CPU above 85% for 3 min
**Context:** In INC-[id], DB CPU was critical from about 13:58, but the alert's 10-minute `for` delayed the page to 14:06. A faster saturation alert would have cut time to detect.
**Acceptance criteria:**
- [ ] Alert fires at CPU > 85% for 3 min and routes to the checkout on-call
- [ ] Backtest over the last 30 days shows no more than 2 non-incident fires
- [ ] The alert annotation links to the orders-db runbook
**Priority and due:** P1, +1 week
**Labels:** INC-[id], detect

### Ticket 4
**Title:** Make canary deploys mandatory for all checkout-api releases
**Context:** Rewritten from "Improve canary process". INC-[id]'s release skipped the canary because it was labelled "UI-only change", even though it changed a database query.
**Acceptance criteria:**
- [ ] The Argo rollout for checkout-api always sends 5% of traffic to the canary for 15 min; the skip label is removed
- [ ] The canary auto-aborts if checkout success drops by more than 1 point or DB CPU rises by more than 20 points
- [ ] Skipping the canary needs written approval from the on-call engineering manager
**Priority and due:** P1, +2 weeks
**Labels:** INC-[id], prevent

### Ticket 5
**Title:** Grow staging order_items to production-like volume
**Context:** Staging has 2M order_items rows against 380M in prod, so the slow query looked fast in testing during INC-[id]. Realistic volume makes performance problems visible before release.
**Acceptance criteria:**
- [ ] Staging order_items holds at least 100M anonymised or synthetic rows
- [ ] The refresh job runs weekly and is documented
- [ ] The confirmation query from 2026.12.08-3 reproduces the sequential scan in staging without the new index
**Priority and due:** P2, +6 weeks
**Labels:** INC-[id], prevent

### Ticket 6
**Title:** Add one-click rollback steps to the checkout runbook
**Context:** In INC-[id], rollback took 9 minutes from decision to completion (14:15 to 14:24). Clear steps and pre-approved authority would make the next one faster.
**Acceptance criteria:**
- [ ] wiki/checkout has an Argo rollback section with exact steps and expected duration
- [ ] The on-call engineer may roll back without IC approval when checkout success is below 95%
- [ ] Rollback is drilled once in staging, and the time is recorded
**Priority and due:** P2, +3 weeks
**Labels:** INC-[id], mitigate

### Follow-up review
**Date:** 30 days after the incident (set the exact date when filing).

The three tickets that most reduce repeat risk:
1. **Ticket 4 (mandatory canary).** It catches this whole class of bug at 5% of traffic.
2. **Ticket 2 (query plan review).** It stops the bad query before merge.
3. **Ticket 3 (faster DB CPU page).** It cuts detection from about 8 min to about 3 min if something still slips through.
