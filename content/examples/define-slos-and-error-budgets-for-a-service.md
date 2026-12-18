## Input: service_description
invoice-api for Quillstone, a B2B invoicing SaaS. Go service on Kubernetes behind an nginx ingress. Postgres (primary + 1 replica), S3 for PDFs, and a worker pool that renders invoice PDFs from an SQS queue. Monitoring: Prometheus + Grafana, Alertmanager to PagerDuty. Ingress exports nginx_ingress_controller_requests and request duration histograms; workers export pdf_render_jobs_total and pdf_render_duration_seconds.

## Input: user_journeys
1. Finance users create and send invoices (POST /v2/invoices). Customers say a failed send is the worst thing that can happen.
2. Customers' accounting integrations (about 40 partners) poll GET /v2/invoices and GET /v2/invoices/{id} every few minutes.
3. Invoice recipients open the emailed PDF link. The PDF must exist by the time the email arrives (sent 2 minutes after creation).

## Input: historical_metrics
Last 90 days:
- POST /v2/invoices: ~900k requests per 28 days; 5xx rate 0.07% (99.93% success); 97.8% under 400 ms, 99.3% under 800 ms.
- GET endpoints: ~6.3M requests per 28 days; 99.98% success.
- PDF jobs: ~840k per 28 days; 99.4% finished within 60 s of enqueue, 99.9% within 120 s.
- Incidents: 14 Oct database failover, 47 min of elevated POST errors (counted in the figures above); 2 Nov queue backlog, PDFs delayed up to 9 min for 25 min.

## Output
### 1. SLI/SLO table

| Journey | SLI (good / valid) | Measurement source | SLO target | Window | Allowed bad per window | Historical performance |
|---|---|---|---|---|---|---|
| Create invoice: availability | POST /v2/invoices responses not 5xx / all POST requests except 4xx | Ingress request counter | 99.9% | 28-day rolling | 40.3 min at full outage, or ~900 failed requests | 99.93% |
| Create invoice: latency | POST requests served in under 800 ms / valid POST requests | Ingress duration histogram | 99% | 28-day rolling | ~9,000 slow requests | 99.3% |
| Partner reads: availability | GET /v2/invoices* not 5xx / all GET except 4xx | Ingress request counter | 99.95% | 28-day rolling | 20.2 min at full outage, or ~3,150 failed requests | 99.98% |
| PDF ready in time | Jobs completed within 120 s of enqueue / all jobs enqueued | Worker histogram | 99.5% | 28-day rolling | ~4,200 late PDFs | 99.9% |

### 2. SLI queries
```promql
# Create invoice availability (ratio of good events, 28d)
sum(rate(nginx_ingress_controller_requests{service="invoice-api",method="POST",path="/v2/invoices",status!~"5..|4.."}[28d]))
/
sum(rate(nginx_ingress_controller_requests{service="invoice-api",method="POST",path="/v2/invoices",status!~"4.."}[28d]))

# Create invoice latency: share of requests under 800 ms
sum(rate(nginx_ingress_controller_request_duration_seconds_bucket{service="invoice-api",method="POST",path="/v2/invoices",le="0.8"}[28d]))
/
sum(rate(nginx_ingress_controller_request_duration_seconds_count{service="invoice-api",method="POST",path="/v2/invoices"}[28d]))

# PDF ready within 120 s
sum(rate(pdf_render_duration_seconds_bucket{le="120"}[28d]))
/
sum(rate(pdf_render_duration_seconds_count[28d]))
```
Precompute the 5m, 30m, 1h and 6h error ratios as recording rules (`slo:create_errors:ratio_rate1h` and so on) for the alerts below.

### 3. Burn-rate alerts

| Alert | Condition (both windows) | Budget used if sustained | Route |
|---|---|---|---|
| Fast burn | Error ratio > 14.4 × budget over 1h **and** 5m (create: > 1.44%; reads: > 0.72%) | ~2% in 1 hour | Page |
| Slow burn | Error ratio > 6 × budget over 6h **and** 30m (create: > 0.6%; reads: > 0.3%) | ~5% in 6 hours | Page in business hours, ticket overnight |
| Budget trend | Ratio > 1 × budget over 3 days | ~11% in 3 days | Ticket |

Apply the same rules to latency (bad ratio > 14.4% over 1h and 5m) and to PDF timeliness.

### 4. Error budget policy
- **50% consumed:** the team reviews the top budget consumers at the weekly ops review; no change to releases.
- **75% consumed:** risky changes (schema migrations, dependency upgrades) need tech lead sign-off. At least one engineer works on reliability until the budget recovers.
- **100% consumed:** freeze feature releases for that journey until the 28-day SLI is back above target. Security fixes and reliability work are exempt. Exceptions need approval from the engineering manager and the product lead, and are recorded in the ops log.

### 5. Exclusions
- **4xx responses:** client errors, such as validation failures, are not service failures.
- **Planned maintenance:** only if announced 72 hours ahead and under 30 min per month. Partners rely on reads, so be strict.
- **Synthetic checks and internal load tests**, filtered by user-agent: not user traffic.
- **Jobs for invoices deleted before rendering:** no user waits for them.

### 6. Rationale
- **Create availability, 99.9%:** close to the 99.93% achieved, which already includes the 47-minute failover. A repeat of that failover would use most or all of a 28-day budget, which is the right signal.
- **Create latency, 99% under 800 ms:** slightly below the 99.3% achieved. A 400 ms threshold (97.8%) would page on normal noise.
- **Reads, 99.95%:** partners poll constantly and retry, so this is achievable (99.98%) and protects integrations without being impossible.
- **PDF, 99.5% within 120 s:** the 120-second threshold matches the 2-minute email delay, which is what recipients feel. The target sits below the 99.9% achieved because render workers are a new dependency with little history; at about 30 jobs a minute, a 25-minute backlog like 2 November's costs about 750 late PDFs, so the budget absorbs a few of those but not a pattern. Run it for a quarter, then consider 99.9%.

### 7. Open questions
- Should the first two SLOs be per customer tier? A large customer's failed batch could hide inside the global ratio.
- Is a 2xx from POST enough, or must the invoice email actually be sent? Ask the product owner.
- What retry behaviour do partners have? It affects whether short read outages matter at all.
- Who approves budget exceptions when the engineering manager is away?
