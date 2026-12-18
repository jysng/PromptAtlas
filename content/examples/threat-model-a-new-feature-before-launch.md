## Input: feature_design
"Share report via link" for Ledgerleaf (multi-tenant bookkeeping SaaS). An accountant opens a monthly P&L report and clicks Share. Backend creates a share record and returns a URL like https://app.ledgerleaf.example/s/{token}. Anyone with the link can view a read-only HTML version and download a PDF, no login. Links expire after 30 days by default; accountant can revoke from a "Shared links" list.

Endpoints:
- POST /api/reports/{report_id}/shares  (auth) -> {token, url, expires_at}
- GET /api/shares?org_id={org_id}  (auth) -> list
- DELETE /api/shares/{share_id}  (auth)
- GET /s/{token}  (public) -> HTML report
- GET /s/{token}/pdf  (public) -> PDF generated on demand by pdf-renderer service

## Input: tech_stack
React SPA, Node/Express API behind an AWS ALB with AWS WAF (managed rule set). Auth via Auth0, JWT with org_id claim. Postgres (shared schema, org_id column). pdf-renderer is a headless Chromium container in the same VPC. Secrets in AWS Secrets Manager. Logs to Datadog. No rate limiting at the app layer today.

## Input: data_classification
Confidential: client financial statements (revenue, expenses, payroll totals, bank balances). Contains business names and sometimes sole traders' personal names.

## Output
### 1. System summary
1. Accountant's browser calls the API with an Auth0 JWT. [TB1: internet to API]
2. API creates a share record (token, report_id, org_id, expires_at) in Postgres.
3. Anonymous viewer requests `/s/{token}`; API looks up the token and renders the report. [TB2: unauthenticated internet to API]
4. API asks pdf-renderer to render the report page to PDF. [TB3: API to headless Chromium]
5. Share links leave Ledgerleaf by email or chat and may be forwarded. [TB4: Ledgerleaf to third-party channels]

### 2. Assets and attackers
**Assets:** client financial statements; share tokens; tenant isolation between accounting firms; pdf-renderer's network position inside the VPC.

**Attackers:**
- **External, unauthenticated:** guesses or harvests tokens.
- **Authenticated user from another tenant:** tampers with IDs in API calls.
- **Unintended recipient:** receives a forwarded link.
- **Malicious report content:** a client-controlled field (for example a ledger description) that reaches the renderer.

### 3. Threat table

| ID | Boundary | STRIDE | Threat | L | I | Existing control | Required control | Launch blocker? |
|---|---|---|---|---|---|---|---|---|
| T1 | TB1 | Elevation of privilege | User from firm A calls POST /api/reports/{report_id}/shares with firm B's `report_id` and gets a public link to B's report | M | H | JWT has org_id (not checked on report) | Check `report.org_id == jwt.org_id` before creating a share | Yes |
| T2 | TB1 | Information disclosure | User changes `org_id` in GET /api/shares?org_id= to list another firm's links and tokens | H | H | None stated | Ignore the query parameter; scope to the JWT's org_id | Yes |
| T3 | TB1 | Tampering | User deletes another firm's share via DELETE /api/shares/{share_id} | M | M | None stated | Ownership check on share_id | Yes |
| T4 | TB2 | Information disclosure | Attacker enumerates tokens if they are short or sequential | M | H | None stated | 128-bit random tokens; store only a hash | Yes |
| T5 | TB2 | Denial of service | Bot hammers /s/{token}/pdf, each request launching Chromium | H | M | AWS WAF managed rules | Rate limit per IP and per token; cache PDF per share | Yes |
| T6 | TB2 | Information disclosure | Revoked or expired link still serves a cached PDF via CDN or browser cache | M | H | None stated | Check expiry and revocation on every request; `Cache-Control: no-store` | Yes |
| T7 | TB3 | Elevation of privilege | Report field containing HTML makes Chromium fetch internal URLs (SSRF to cloud metadata or internal services) | M | H | None stated | Escape all report fields; block renderer egress except the API; disable JS if not needed | Yes |
| T8 | TB2 | Information disclosure | Token leaks via `Referer` to third-party scripts or fonts on the share page | M | M | None stated | `Referrer-Policy: no-referrer`; no third-party assets on /s/ pages | No |
| T9 | TB4 | Information disclosure | Forwarded link reaches unintended people; no way to tell who viewed | H | M | 30-day expiry, revoke | View log per share shown to accountant; optional shorter expiry | No |
| T10 | TB2 | Repudiation | Firm disputes that a report was ever shared or viewed | L | M | Datadog logs | Audit events for create, view, download, revoke with share_id | No |
| T11 | TB2 | Information disclosure | Search engines index shared pages | L | H | None stated | `X-Robots-Tag: noindex` on /s/ routes | No |

### 4. Launch blockers
- [ ] T1, T2, T3: tenant ownership checks on all three authenticated share endpoints (Backend lead)
- [ ] T4: 128-bit random tokens, stored hashed (Backend lead)
- [ ] T5: rate limiting and PDF caching on public routes (Platform engineer)
- [ ] T6: expiry and revocation checked on every request; no-store caching (Backend lead)
- [ ] T7: output escaping and egress lockdown for pdf-renderer (Platform engineer)

### 5. Security test cases
1. As firm A, create a share for a firm B `report_id`; expect 403 or 404.
2. As firm A, call GET /api/shares?org_id=<firm B>; expect only firm A's shares.
3. As firm A, DELETE a firm B `share_id`; expect 404 and the share still active.
4. Revoke a link, then request HTML and PDF; expect 410 for both, including through the CDN.
5. Set a ledger description to an HTML tag pointing at an internal address; generate the PDF; confirm no outbound request in renderer egress logs.
6. Send 200 PDF requests in a minute from one IP; expect 429 after the limit.
7. Generate 10,000 tokens; confirm length and randomness, and that the database stores hashes only.

### 6. Assumptions and open questions
- (assumed) Reports render from server data only and client-entered descriptions appear in them.
- (assumed) A CDN may sit in front of /s/ routes. Is there one?
- Does pdf-renderer need JavaScript or outbound internet access at all?
- Should firms be able to disable public sharing for their organisation?
- Do sole traders' names make some reports personal data, requiring a privacy review?
