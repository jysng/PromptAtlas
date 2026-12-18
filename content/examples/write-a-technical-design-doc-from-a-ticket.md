## Input: ticket
SHIP-311: Customers want webhooks when a shipment's status changes (picked_up, in_transit, delivered, exception) so they can stop polling GET /shipments/:id. Several large merchants poll every 30s. Must let customers register a URL in the dashboard and verify payloads are from us.

## Input: system_context
- shipments-service (Go): owns shipments table in Postgres. Status updates arrive from carrier integrations, ~2M status changes/day, peaks of ~120/s in the evening.
- Status changes are already published to a Kafka topic shipment.status.v1 (used by analytics).
- Public API gateway handles auth with API keys per merchant.
- Merchant dashboard (React) talks to account-service (Go) for settings.
- Polling traffic on GET /shipments/:id: ~900 req/s, 70% from 15 merchants.
- Team: Platform Integrations (4 engineers).

## Input: constraints
Ship v1 in 6 weeks. Go and Postgres only for new services (no new datastores without architecture review). Must not slow down carrier status ingestion. SOC 2: secrets encrypted at rest.

## Output
### 1. Summary
Merchants poll `GET /shipments/:id` about 900 times per second to detect status changes, which is wasteful for them and for us. We propose a new `webhook-dispatcher` service that consumes the existing `shipment.status.v1` Kafka topic and delivers signed HTTP callbacks with retries. The main trade-off is a new service to operate in exchange for keeping all delivery load and failure handling out of `shipments-service`.

### 2. Goals and non-goals
**Goals**
- Deliver 99% of webhooks within 60 seconds of the status change.
- Merchants can register, test and disable one or more endpoints in the dashboard.
- Every payload is signed so merchants can verify it came from us.
- Cut polling traffic from the top 15 merchants by 50% within 3 months of launch.

**Non-goals**
- Event types other than shipment status in v1.
- Guaranteed ordering across shipments.
- Exactly-once delivery (we provide at-least-once with an event ID for deduplication).

### 3. Background
Status changes already flow to Kafka topic `shipment.status.v1` for analytics, so no change to ingestion is needed. Merchants authenticate to the public API with API keys; settings live in `account-service`. Peak load is about 120 status changes per second.

### 4. Options considered

| Option | How it works | Pros | Cons | Effort | Risk |
|---|---|---|---|---|---|
| A. Send from shipments-service | HTTP call after each status write | Simplest, no new service | Slow merchant endpoints back up ingestion; violates constraint | S | High |
| B. New dispatcher on Kafka + Postgres retry queue | Consumer reads topic, sends, stores failed attempts for retry | Isolates load; reuses existing topic; Go and Postgres only | New service to run | M | Medium |
| C. Managed webhook vendor | Forward events to a third-party service | Fast to build, dashboard included | New vendor and data flow need security and architecture review; per-event cost | S | Medium |

**Recommendation: Option B.** A is ruled out by the ingestion constraint; C is unlikely to clear vendor review within 6 weeks.

### 5. Proposed design
**Components**
- `account-service`: CRUD for webhook endpoints; generates signing secrets.
- `webhook-dispatcher` (new, Go): consumes `shipment.status.v1`, matches merchant endpoints, signs and delivers, schedules retries.
- Postgres (new database in the existing cluster): `webhook_endpoints`, `webhook_deliveries`.

**Data model**
```sql
CREATE TABLE webhook_endpoints (
  id UUID PRIMARY KEY, merchant_id BIGINT NOT NULL,
  url TEXT NOT NULL, secret_encrypted BYTEA NOT NULL,
  enabled BOOLEAN NOT NULL DEFAULT true, created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE TABLE webhook_deliveries (
  id UUID PRIMARY KEY, endpoint_id UUID NOT NULL REFERENCES webhook_endpoints(id),
  event_id UUID NOT NULL, attempt INT NOT NULL, status TEXT NOT NULL,
  next_attempt_at TIMESTAMPTZ, response_code INT, created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX ON webhook_deliveries (next_attempt_at) WHERE status = 'retrying';
```

**Payload sent to merchants**
```http
POST https://merchant.example/hooks
X-Signature: t=1766140800,v1=<hex HMAC-SHA256 of "t.body">
{"event_id":"8c1e…","type":"shipment.status_changed","shipment_id":"shp_93KD","status":"delivered","occurred_at":"2026-12-19T18:02:11Z"}
```

**Main flow**
1. Carrier update is written by `shipments-service` and published to Kafka (unchanged).
2. Dispatcher consumes the event, loads enabled endpoints for the merchant (cached 60 s).
3. Dispatcher signs and POSTs with a 5 s timeout.
4. A 2xx marks the delivery done; otherwise it is stored as `retrying` with exponential backoff (1 min to 6 h, 8 attempts).
5. A retry worker polls `next_attempt_at` and redelivers; after the final attempt the delivery is marked failed and the merchant is emailed.

### 6. Failure modes

| Failure | Effect on users | Detection | Mitigation |
|---|---|---|---|
| Merchant endpoint slow or down | Delayed webhooks for that merchant | Per-endpoint failure rate | Timeouts, backoff, per-endpoint concurrency cap |
| Dispatcher lag behind Kafka | All webhooks late | Consumer lag alert above 60 s | Scale consumers by partition |
| Secret leaked by merchant | Forged payloads possible | Merchant report | Rotate secret; support two active secrets during rotation |
| Registered URL points at internal network | SSRF into our VPC | Validation logs | Resolve and block private IP ranges at send time |

### 7. Rollout plan
- Feature flag per merchant; start with 3 of the top 15 polling merchants.
- New tables only; no migration of existing data. **Signature scheme becomes a public contract once merchants integrate; changing it later is a breaking change.**
- Rollback: disable the flag; the dispatcher stops sending, events remain in Kafka.
- Success metric: p99 delivery under 60 s, and polling from pilot merchants down 50% after 4 weeks.

### 8. Testing strategy
- Unit: signing, backoff schedule, endpoint matching.
- Integration: Kafka to a mock merchant server, including 500s, timeouts and redirects.
- Load: replay 120 events/s for 1 hour with 10% failing endpoints (assumption: peak stays under 120/s through Q1).
- Security: SSRF tests with private and link-local URLs.

### 9. Open questions
1. Which key management service should encrypt `secret_encrypted`? (Security)
2. Do analytics consumers rely on the current `shipment.status.v1` schema staying unchanged? (Data team)
3. Should failed-delivery emails go to the account owner or a technical contact? (Product)

### 10. Work breakdown
1. Endpoint tables and CRUD in account-service (2 days)
2. Dashboard UI for endpoints and test event (3 days)
3. Dispatcher consumer and endpoint matching (3 days)
4. Signing and delivery with timeouts and SSRF guard (2 days)
5. Retry worker and backoff (2 days)
6. Failed-delivery email (1 day)
7. Metrics, alerts and dashboards (2 days)
8. Merchant docs with signature verification samples (2 days)
9. Load and security tests (2 days)
