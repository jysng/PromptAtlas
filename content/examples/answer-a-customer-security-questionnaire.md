## Input: questions
1. Do you hold a current SOC 2 Type II report?
2. Is customer data encrypted at rest and in transit? Specify algorithms.
3. Do you support SSO via SAML 2.0?
4. Is MFA enforced for all employees accessing production?
5. Will you notify us of a security incident affecting our data within 24 hours?
6. Can customer data be stored exclusively in the EU?
7. How often do you perform third-party penetration testing?
8. Do you allow customers to audit your facilities?
9. Do you perform background checks on employees?
10. What is your RPO/RTO?

## Input: approved_sources
SOC 2 Type II summary (audit period 1 Jan - 31 Dec 2025, issued Feb 2026, auditor: Harlow & Pike LLP). Controls include encryption, MFA, access reviews, change management.

Information Security Policy v4.2:
- 3.1 Data encrypted at rest with AES-256 (cloud provider managed keys). TLS 1.2+ in transit.
- 4.4 MFA required for all workforce access to production and admin consoles.
- 7.2 Security incidents affecting customer data: customers notified "without undue delay, and in any case within 72 hours of confirmation".
- 9.1 Annual penetration test by an independent firm; summary available under NDA.

Previous approved answer (Q: SSO): "Fieldnote supports SAML 2.0 SSO on the Business and Enterprise plans, with Okta, Entra ID and Google Workspace tested."

Architecture note: production runs in AWS us-east-1, backups in us-west-2. EU region on roadmap, no date.

## Input: company_context
Fieldnote, a B2B SaaS tool for field service teams to capture site reports and photos. Hosted on AWS (US). SOC 2 Type II. No ISO 27001. Customers are mid-size facilities and construction firms; this questionnaire is from a UK-based prospect.

## Output
### 1. Answer table

| # | Question (shortened) | Answer | Response text | Source | Confidence |
|---|---|---|---|---|---|
| 1 | Current SOC 2 Type II | Yes | Fieldnote holds a SOC 2 Type II report covering 1 January to 31 December 2025, issued February 2026 by an independent auditor. The report is available under NDA. | SOC 2 summary | High |
| 2 | Encryption at rest and in transit | Yes | Customer data is encrypted at rest with AES-256 using cloud provider managed keys, and in transit with TLS 1.2 or higher. | InfoSec Policy 3.1 | High |
| 3 | SAML 2.0 SSO | Yes | Fieldnote supports SAML 2.0 SSO on the Business and Enterprise plans, with Okta, Entra ID and Google Workspace tested. | Previous approved answer (SSO) | High |
| 4 | MFA for production access | Yes | MFA is required for all workforce access to production systems and admin consoles. | InfoSec Policy 4.4; SOC 2 summary | High |
| 5 | Incident notice within 24 hours | No | We notify affected customers without undue delay, and in any case within 72 hours of confirming a security incident affecting their data. | InfoSec Policy 7.2 | High |
| 6 | EU-only data storage | No | Customer data is currently hosted in AWS US regions (production in us-east-1, backups in us-west-2). EU hosting is not available today. | Architecture note | Needs review |
| 7 | Third-party pentest frequency | Yes | An independent firm performs a penetration test annually. A summary of the latest test is available under NDA. | InfoSec Policy 9.1 | High |
| 8 | Customer facility audits | N/A | Fieldnote runs on AWS and does not operate its own data centres. We provide our SOC 2 Type II report in place of on-site audits. | Company context; SOC 2 summary | Needs review |
| 9 | Employee background checks | – | Not covered by approved sources. | None | Unknown |
| 10 | RPO / RTO | – | Not covered by approved sources. | None | Unknown |

2 of 10 questions (20%) are Unknown, below the 30% threshold, so a call is not required.

### 2. Needs an owner
- **Q6 EU storage (Engineering, Legal):** confirm the wording for the EU region roadmap. Do not share a date until one is approved. Legal should confirm whether our transfer mechanism (for example, standard contractual clauses) can be cited.
- **Q8 Customer audits (Legal):** confirm whether contracts grant any audit rights beyond the SOC 2 report, such as a written questionnaire once a year.
- **Q9 Background checks (HR):** state whether checks are run, for which roles, and in which countries.
- **Q10 RPO / RTO (Engineering):** provide tested recovery point and recovery time figures and the date of the last restore test.

### 3. Risky commitments
- **Q5, 24-hour notification.** Answering "Yes" would commit us to a timeline three times shorter than policy. Keep the 72-hour wording; if the prospect insists, route to Legal for a contract-level decision.
- **Q6, EU-only storage.** Avoid "planned for next year" or similar. Suggested wording: "EU hosting is on our roadmap; we will share timing once it is confirmed."
- **Q8, audit rights.** "Yes" would allow on-site or ad hoc audits. Suggested wording: "We provide our SOC 2 Type II report and answer follow-up questions in writing."
- **Q10, RPO / RTO.** Do not quote numbers until Engineering confirms tested figures; customers often write them into SLAs.

### 4. Evidence to attach
- SOC 2 Type II report (2025 period), under NDA
- Penetration test executive summary, under NDA
- Information Security Policy excerpts: sections 3.1, 4.4, 7.2 and 9.1
- SSO setup guide for SAML 2.0
- Subprocessor list showing AWS hosting regions (useful context for Q6)
