## Input: design_doc
Service: notify-hub (new). Sends transactional emails and SMS for all Corvane product teams.
- Internal REST API: POST /v1/messages {template_id, recipient, variables}. Called by other services over the internal mesh. Auth: shared API key per calling service, passed in X-Api-Key header, stored in each caller's env vars.
- Templates are Handlebars, editable by product managers in an internal admin UI (SSO via Okta, any employee can log in).
- Sends via third-party providers (email provider and SMS provider) using API keys stored in AWS Secrets Manager.
- Stores every message (recipient, rendered body, status) in DynamoDB for 2 years "for debugging".
- Provider delivery webhooks hit a public endpoint POST /webhooks/{provider}; no signature check yet ("TODO").
- Runs on EKS, logs to CloudWatch including full request bodies.

## Input: security_standards
SEC-AUTH-2: service-to-service calls must use mTLS identities from the mesh, not shared secrets.
SEC-AUTH-5: admin tools require role-based access; least privilege.
SEC-DATA-3: personal data retained no longer than 90 days unless a documented legal basis exists.
SEC-LOG-1: logs must not contain secrets or full personal data (mask emails, phone numbers).
SEC-NET-4: public endpoints must authenticate the caller (signatures, tokens, or mTLS).
SEC-SECRETS-1: secrets in Secrets Manager, rotated at least every 180 days.

## Input: data_classification
Confidential (personal data): customer email addresses, phone numbers and message bodies that may include names, order details and one-time passcodes.

## Output
*The findings report from the previous step raised 8 findings: 2 High marked must fix before launch (unsigned public webhooks; one-time passcodes and personal data in logs and 2-year storage), 3 Medium (shared API keys instead of mesh mTLS, any employee can edit templates, no template variable escaping review) and 3 Low.*

### 1. Decision
**Approved with conditions.** notify-hub's design is sound in its use of Secrets Manager and the internal mesh, but two High findings expose customer personal data and one-time passcodes and must be fixed and verified before launch. Medium findings are accepted for a short, dated follow-up because the service is reachable only from the internal mesh and the admin UI is behind Okta.

### 2. Launch conditions
- [ ] **F1 (High): Verify provider webhook signatures** on POST /webhooks/{provider}; reject unsigned or replayed requests (timestamp window of 5 minutes or less). Meets SEC-NET-4. Verified by a test sending an unsigned webhook and expecting 401. *Owner: notify-hub tech lead.*
- [ ] **F2a (High): Stop logging full request bodies.** Mask recipients and drop rendered bodies and template variables from CloudWatch logs. Meets SEC-LOG-1. Verified by a log sample review after a test send. *Owner: notify-hub tech lead.*
- [ ] **F2b (High): Retain message records for 90 days**, using a DynamoDB TTL, and never store rendered one-time passcodes (store the template ID and a redacted body instead). Meets SEC-DATA-3. Verified by inspecting TTL configuration and a stored OTP message record. *Owner: notify-hub tech lead, with Privacy sign-off on the 90-day period.*
- [ ] **Existing CloudWatch log groups from testing** purged or set to short retention before real customer traffic. *Owner: Platform engineer.*

### 3. Post-launch commitments

| Finding | Severity | Commitment | Due date | Risk owner |
|---|---|---|---|---|
| F3: Shared API keys between services instead of mesh mTLS identities (SEC-AUTH-2) | Medium | Move callers to mesh identity authorisation; until then rotate keys every 90 days | Launch + 60 days | Engineering manager, notify-hub |
| F4: Any employee can edit templates (SEC-AUTH-5) | Medium | Add "template editor" role in Okta; log template changes with author | Launch + 30 days | Product owner, notify-hub |
| F5: Template variables rendered without an escaping review | Medium | Enforce escaped Handlebars expressions and add a review check for triple-brace output | Launch + 30 days | notify-hub tech lead |
| F6 to F8: Low findings (from the report) | Low | Address in normal backlog | Launch + 90 days | notify-hub tech lead |

### 4. Sign-off record
Security design review of notify-hub, the shared transactional email and SMS service, covering its internal API, admin template UI, provider integrations, webhook endpoint, DynamoDB message store and logging. Review date: [date]. Reviewers: [security reviewer], [notify-hub tech lead]. Data classification: Confidential personal data, including one-time passcodes. Decision: approved with conditions. Launch requires verified fixes for webhook signature checks, removal of personal data and passcodes from logs, and 90-day retention without stored passcodes. Three Medium findings (shared API keys, broad template editing access and template escaping) are accepted with named owners and due dates 30 to 60 days after launch. Re-review is required if notify-hub adds new channels, new external providers, new data types, or becomes callable from outside the internal mesh.
