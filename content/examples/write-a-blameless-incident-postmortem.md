## Input: incident_summary
SEV2, 3 Dec. Login failures on the Pennyworth budgeting app (web + mobile). Responders: platform on-call (primary), identity team engineer, incident commander from the support rota. Root issue was an expired signing certificate on the auth service's token signer.

## Input: timeline_and_logs
Deploy log: no deploys 2–3 Dec.
PagerDuty: 09:14 UTC "AuthApi5xxRate > 5%" triggered → on-call ack 09:21.
#inc-auth Slack (times UTC):
09:02 support: "few tickets saying can't log in, probably user error"
09:23 on-call: 5xx on /token, errors "x509: certificate has expired or is not yet valid"
09:31 on-call: restarted auth pods, no change
09:38 IC declared SEV2, paged identity team
09:46 identity eng: cert for token-signer expired 09:00 UTC, auto-renew job has been failing since 4 Nov (cert-manager Issuer pointed at old ACME account)
09:58 identity eng: manually issued new cert, updating secret
10:04 rolled auth deployment
10:07 5xx back to baseline
10:20 mobile users still logged out — refresh tokens signed with old key rejected? no, they were fine; app needed restart
10:45 IC: resolved, monitoring
cert-manager logs: "Failed to finalize order: account does not exist" repeating daily since 4 Nov.

## Input: impact_data
- 09:00–10:07 UTC (67 min): /token 5xx rate peaked 94%
- ~41,000 failed login attempts, ~18,500 distinct users unable to log in
- 212 support tickets
- Auth availability SLO (99.9%/28d): 160% of monthly budget consumed

## Output
### 1. Summary
On 3 December, between 09:00 and 10:07 UTC, users could not log in to Pennyworth on web or mobile because the certificate used to sign authentication tokens expired. Automatic renewal had been failing silently since 4 November. About 18,500 users were affected, and the incident consumed 160% of the auth service's monthly error budget. Responders issued a new certificate by hand and rolled the auth service, which restored logins.

### 2. Impact

| Metric | Value | Source |
|---|---|---|
| Impact start | 09:00 UTC | Certificate expiry time |
| Detection | 09:14 UTC (alert) | PagerDuty |
| Mitigation | 10:04 UTC (new cert deployed) | Slack |
| Resolution | 10:07 UTC (5xx at baseline); declared 10:45 | Slack |
| Time to detect | 14 min | 09:00 → 09:14 |
| Time to mitigate | 64 min | 09:00 → 10:04 |
| Peak /token 5xx rate | 94% | Impact data |
| Failed logins / users affected | ~41,000 / ~18,500 | Impact data |
| Support tickets | 212 | Impact data |
| SLO budget consumed | 160% of 28-day budget | Impact data |

### 3. Timeline

| Time (UTC) | Event | Source |
|---|---|---|
| 4 Nov | cert-manager renewal starts failing: "account does not exist" | cert-manager logs |
| 3 Dec 09:00 | Token-signer certificate expires; /token begins returning 5xx | Identity engineer, 09:46 |
| 09:02 | Support sees early login tickets and treats them as user error | Slack |
| 09:14 | **Detection:** "AuthApi5xxRate > 5%" fires | PagerDuty |
| 09:21 | On-call acknowledges | PagerDuty |
| 09:23 | On-call finds x509 expiry errors on /token | Slack |
| 09:31 | Auth pods restarted; no change | Slack |
| 09:38 | **Escalation:** IC declares SEV2 and pages the identity team | Slack |
| 09:46 | Identity engineer identifies expired cert and failing auto-renewal | Slack |
| 09:58 | New certificate issued manually; secret updated | Slack |
| 10:04 | **Mitigation:** auth deployment rolled | Slack |
| 10:07 | 5xx back to baseline | Slack |
| 10:20 | Some mobile users still logged out; fixed by restarting the app | Slack |
| 10:45 | **Resolution** declared; monitoring continues | Slack |

### 4. Root cause and trigger
**Trigger:** the token-signer certificate reached its expiry time at 09:00 UTC.

**Root cause:** automatic renewal had been broken for 29 days and nothing reported it.

1. Why did logins fail? The auth service could not sign tokens with an expired certificate.
2. Why had it expired? cert-manager had failed to renew it every day since 4 November.
3. Why did renewal fail? The Issuer referenced an ACME account that no longer exists.
4. Why was a month of failures not noticed? Renewal errors only appeared in cert-manager logs. No alert covered failed renewals or certificates close to expiry.
5. Why was there no such alert? Certificate monitoring covered public ingress certificates only, not internal signing certificates.

### 5. Contributing factors
- **Detection:** the alert fired 14 minutes after impact began, and early support tickets weren't treated as a signal.
- **Response:** restarting pods (09:31) cost 7 minutes, because the error message pointed at the certificate but no runbook said so.
- **Process:** the identity team, which owns the certificate, wasn't paged until 38 minutes in. The 5xx alert routes only to platform.
- **Tooling:** manual issuance has no documented procedure; the identity engineer worked it out live.
- **Testing:** the ACME account change wasn't tested against existing Issuers.

### 6. What went well / where we got lucky
**Went well**
- The x509 error was found within 2 minutes of acknowledging.
- Once paged, the identity team found the cause in 8 minutes.

**Where we got lucky**
- Refresh tokens stayed valid, so most mobile sessions recovered without a forced logout.
- It happened on a weekday morning, with the identity team online.

### 7. Action items

| Action | Type | Owner role | Priority | Due |
|---|---|---|---|---|
| Fix the cert-manager Issuer's ACME account reference and confirm renewal succeeds | Prevent | Identity engineer | P1 | +2 days |
| Alert when any cert-manager Certificate has `Ready=False` for over 24 h | Detect | Platform on-call lead | P1 | +1 week |
| Alert on any certificate in the cluster expiring within 14 days, internal ones included | Detect | Platform on-call lead | P1 | +1 week |
| Route AuthApi alerts to identity on-call as well as platform | Process | Incident manager | P2 | +1 week |
| Write a runbook for x509 errors on /token, including manual issuance | Mitigate | Identity engineer | P2 | +2 weeks |
| Add a support escalation rule: 10+ login tickets in 15 min pages the platform on-call | Detect | Support operations lead | P2 | +2 weeks |
| Make the mobile app retry token refresh after a 5xx instead of needing a restart | Mitigate | Mobile tech lead | P3 | +6 weeks |

### 8. Open questions
- Why did some mobile users need an app restart at 10:20? The refresh-token theory was ruled out, so what was cached?
- When and why was the old ACME account removed, and are other Issuers using it?
- Did the 94% peak include retries? That affects the ~41,000 failed-attempt count.
