## Input: alert_definition
- alert: SearchApiHighLatency
  expr: histogram_quantile(0.99, sum by (le) (rate(http_request_duration_seconds_bucket{service="search-api"}[1m]))) > 1
  for: 2m
  labels:
    severity: page
    team: discovery
  annotations:
    summary: "search-api p99 latency high"

## Input: firing_history
Last 14 days, 16 fires (from PagerDuty + Grafana; "slow share" = % of requests over 800 ms during the fire):
- 9 fires between 02:00 and 02:25 UTC, every night but 5. Lasted 4–11 min. Slow share 4–7%. No action, auto-resolved. Nightly catalogue reindex runs at 02:00.
- 4 fires between 05:10 and 05:55 UTC. Lasted 2–3 min. Traffic 1–3 req/s. Slow share 1–3%. No action.
- 2 fires during deploys (Tue 14:10, Thu 16:40). 3 min each. Slow share 9% and 11%. No action.
- 1 fire, 11 Dec 19:44 UTC, lasted 34 min. Slow share 61%. On-call found the Postgres connection pool exhausted and raised pool size + restarted pods. Real incident.

## Input: service_context
search-api serves product search for the Marlow & Finch web shop. SLO: 99% of search requests under 800 ms over 28 days. Traffic 40–120 req/s in the day, 1–5 req/s from 04:00 to 07:00 UTC. Prometheus + Alertmanager. Runbook lives in the team wiki.

## Output
### 1. Diagnosis
**Actionable rate: 1 of 16 fires = 6.25%.**

1. **Cause-based, not SLO-based.** A 1-minute p99 reacts to the slowest 1% of requests. The reindex lifts the tail, but only 4–7% of requests were slow.
2. **No traffic floor.** At 1–3 req/s, two slow queries push p99 past 1 s.
3. **Window and `for` too short.** A 3-minute deploy blip outlasts the 2-minute `for`.

### 2. Fire classification

| Fire | Actionable? | Why | Would the new rule fire? |
|---|---|---|---|
| 9 × nightly 02:00–02:25 | No | Reindex; slow share 4–7%, self-resolves | No: 7% < 14.4% |
| 4 × 05:10–05:55 low traffic | No | Too few requests; slow share 1–3% | No: below threshold and traffic guard |
| Deploy Tue 14:10 | No | Rolling restart; slow share 9% for 3 min | No: 9% < 14.4% |
| Deploy Thu 16:40 | No | Rolling restart; slow share 11% for 3 min | No: 11% < 14.4% |
| 11 Dec 19:44 | Yes | Connection pool exhausted; slow share 61% for 34 min | Yes, about 7 min in |

### 3. Revised alert
```yaml
# Recording rules: share of search requests slower than the 800 ms SLO threshold
- record: search:slow_ratio:rate5m
  expr: |
    1 - (
      sum(rate(http_request_duration_seconds_bucket{service="search-api",le="0.8"}[5m]))
      / sum(rate(http_request_duration_seconds_count{service="search-api"}[5m]))
    )
- record: search:slow_ratio:rate30m
  expr: |
    1 - (
      sum(rate(http_request_duration_seconds_bucket{service="search-api",le="0.8"}[30m]))
      / sum(rate(http_request_duration_seconds_count{service="search-api"}[30m]))
    )

- alert: SearchLatencySLOFastBurn
  # 14.4x burn of a 1% budget = more than 14.4% of requests slower than 800 ms.
  # Long window 30m (not the usual 1h) so a 61%-slow incident pages in ~7 min,
  # short window 5m so it stops firing soon after recovery.
  expr: |
    search:slow_ratio:rate30m > 0.144
    and search:slow_ratio:rate5m > 0.144
    # Traffic guard: ignore periods under 5 req/s, where a few requests decide the ratio
    and sum(rate(http_request_duration_seconds_count{service="search-api"}[30m])) > 5
  # No extra "for": the 5m window already smooths short blips
  labels:
    severity: page
    team: discovery
```
Add a ticket-level slow-burn rule: more than 6% slow over both 6h and 30m.

### 4. Severity and routing
- **Fast burn: page.** Search is failing customers, and the on-call engineer can act: check the DB pool, then scale or roll back.
- **Slow burn: ticket** for the next working day.
- **The old p99 graph: dashboard only.**

### 5. Alert annotation
- **Summary:** "Search latency SLO burning fast: more than 14.4% of requests over 800 ms"
- **Description:** "More than 14.4% of search requests have taken over 800 ms for 30 min. At this rate the 28-day error budget is gone in about two days. Check DB connection pool saturation and recent deploys first."
- **Runbook:** "Runbook: search-api latency (team wiki → Discovery → Runbooks)"

### 6. Trade-off
The 11 Dec incident would page about 7 min in (14.4% ÷ 61% × 30 min ≈ 7.1 min) instead of 2 min, so it is 5 min slower. A 20%-slow incident pages after about 22 min. Degradation under 14.4% goes to the slow-burn ticket. Traffic under 5 req/s never pages; confirm that's acceptable.

### 7. Validation plan
- **Backtest:** evaluate the expressions over the last 30 days. They should be true only on 11 Dec.
- **Shadow run, 2 weeks:** deploy the rule with `severity: shadow`, routed to Slack, next to the old rule.
- **Switch** when it has caught every agreed real incident with at most one false fire a week. Then delete `SearchApiHighLatency`.
