## Input: exception_request
From: Priya Ramanathan, Data Engineering lead
We need a static, long-lived access key for a service account so our analytics vendor (Quarrybright) can pull nightly exports from the S3 bucket `exports-nightly-prod`. Quarrybright's ingestion tool doesn't support assumed roles or OIDC yet; they say it's on their roadmap "for H2". We'd like this for 12 months. Without it we have to email CSVs manually every morning, which has already caused two late board reports.

## Input: policy_text
Cloud Access Standard CAS-07, section 3: "Long-lived static credentials (access keys, service account keys) must not be issued for production accounts. Workloads and third parties must authenticate using short-lived credentials via role assumption or workload identity federation. Any static credential that exists must be rotated at least every 90 days."

## Input: system_context
Bucket contains nightly aggregates of order data: order totals by region and product, no customer names, emails, addresses or card data. Production AWS account, in SOC 2 scope. Bucket is private, SSE-KMS encrypted, CloudTrail data events enabled. Quarrybright is an approved vendor with a signed DPA. Exports are around 200 MB per night.

## Output
### 1. Recommendation
**Approve with conditions**, for 90 days with one possible renewal: the data is low sensitivity, the business need is real, and a tightly scoped, monitored key reduces the remaining risk to low.

### 2. Request in brief
- Issue a static access key to a service account so Quarrybright can read nightly exports from `exports-nightly-prod`.
- Quarrybright's tool cannot assume roles or use OIDC today; support is promised for H2 but not dated.
- The manual CSV workaround has caused two late board reports.

### 3. Risk analysis
- **Control intent:** static keys do not expire, so a leaked key gives an attacker durable access.
- **Threat scenario:** the key leaks from Quarrybright's systems or a misconfigured pipeline. An attacker reads exports or, if over-scoped, other production resources.
- **Likelihood: Medium.** The key lives outside our environment, where we cannot see how it is stored.
- **Impact: Low.** The bucket holds aggregated order data with no personal or card data (assumption: no free-text fields that could contain personal data). Impact would be High if the key could write or reach other buckets.
- **Residual risk: Low**, provided the key is read-only on one prefix, restricted to Quarrybright's IP range, rotated and monitored.
- **Audit implication:** the account is in SOC 2 scope. The auditor will look for a documented, time-bound exception with compensating controls and evidence of rotation and log review.

### 4. Alternatives considered

| Alternative | Meets business need? | Effort | Why chosen or rejected |
|---|---|---|---|
| Wait for Quarrybright role support | No | None | No date; late board reports continue |
| Pre-signed URLs generated nightly and sent to Quarrybright | Partly | M | Compliant, but needs a channel their tool can poll |
| Push exports to a vendor-owned bucket (S3 replication or a nightly job) | Yes | M | No credentials leave our account; depends on Quarrybright accepting it. Preferred exit route |
| Scoped static key with compensating controls | Yes | S | Chosen as an interim fix |

### 5. Conditions
- [ ] Dedicated IAM user `svc-quarrybright-read` with no console access and no other permissions.
- [ ] Policy allows only `s3:GetObject` and `s3:ListBucket` on `exports-nightly-prod/quarrybright/*`.
- [ ] `aws:SourceIp` condition limited to Quarrybright's published egress range; ranges confirmed in writing.
- [ ] Key rotated every 30 days, with the new key delivered through the agreed secrets channel, never email.
- [ ] CloudWatch alarm on any request from this user outside the IP range or outside 01:00-04:00 UTC.
- [ ] Weekly review of CloudTrail data events for this user by the Data Engineering lead, logged in the ticket.
- [ ] Contract note requiring Quarrybright to store the key in a secrets manager and report suspected exposure within 24 hours.

### 6. Expiry and review
- **Maximum duration:** 90 days, renewable once to 180 days only if Quarrybright gives a dated delivery for role support.
- **Review triggers:** any alert; a Quarrybright security incident; new data types in the export; Quarrybright shipping role support.
- **Exit plan:** within 60 days, Data Engineering tests the vendor-owned bucket push. If it works, the key is deleted and the exception closed.

### 7. Decision record
Exception EX-2026-041 approved with conditions for Data Engineering to issue a static, read-only access key to analytics vendor Quarrybright for nightly exports from `exports-nightly-prod`, deviating from CAS-07 section 3. Data is aggregated order data with no personal or payment information. Compensating controls: single-prefix read-only policy, vendor IP restriction, 30-day rotation, out-of-hours alerting and weekly log review. Expires 90 days from approval, renewable once only with a dated vendor commitment to role-based access. Exit plan is a push to a vendor-owned bucket. Risk owner: Head of Data Engineering. SOC 2 scope noted for audit evidence.

### 8. Questions for the requester
1. Do the exports contain any free-text fields (order notes, delivery instructions) that might hold personal data?
2. Does Quarrybright publish fixed egress IPs?
3. Would Quarrybright accept a push to a bucket they own?
4. Who at Quarrybright will hold the key, and where will it be stored?
