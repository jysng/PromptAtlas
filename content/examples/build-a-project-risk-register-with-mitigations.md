## Input: project_summary
Replace the paper-and-spreadsheet visitor sign-in at 14 Northgate Health clinics with a tablet check-in system before the new building access policy takes effect on 1 June 2027. Scope: buy 30 tablets and stands, configure the vendor's SaaS check-in app, integrate with the badge printer and the door access system, train front-desk staff, retire paper logs. Budget £120,000. Team: project manager, 1 IT engineer (shared with the service desk), facilities lead, vendor implementation consultant (2 days a week). Rollout plan: pilot at 2 clinics in March, then 4 clinics a fortnight from April.

## Input: known_concerns
- IT engineer is also on the service desk rota and gets pulled into incidents
- Door access system vendor hasn't confirmed their API supports the integration
- Front-desk staff at some clinics are "not keen on tablets"
- Wi-Fi at the older clinics is patchy

## Input: risk_appetite
The 1 June policy date can't move. Budget can flex up to 10% (£12,000). Visitor data must stay in the UK.

## Output
### 1. Risk register

| ID | Risk statement | Category | Likelihood (1–5) | Impact (1–5) | Score | Response | Mitigation actions | Trigger or early warning sign | Owner role | Review date |
|---|---|---|---|---|---|---|---|---|---|---|
| R1 | If the door access API doesn't support the integration, then check-in can't unlock doors or print badges in one step, resulting in missing 1 June or relaunching paper logs | Dependency | 4 | 5 | 20 | Reduce | Request written API confirmation and a sandbox by 31 Jan; design a fallback where reception issues badges manually from the check-in record | No written confirmation by 31 Jan | Project manager | 31 Jan |
| R2 | If the IT engineer is pulled into service desk incidents, then configuration and rollout tasks slip, resulting in rollout waves missing their dates | Resources | 4 | 4 | 16 | Reduce | Agree with the service desk manager to remove the engineer from the rota on rollout weeks; book a backup engineer for rollout days | Engineer logs under 3 project days in any week | Project manager | Weekly |
| R3 | If Wi-Fi at older clinics drops during check-in, then visitors can't sign in, resulting in queues and unrecorded visitors | Technical | 4 | 4 | 16 | Reduce | Wi-Fi survey at all 14 sites by end of Feb; confirm the app's offline mode; budget 4G dongles for weak sites | Survey shows signal below vendor minimum at any site | IT engineer | 28 Feb |
| R4 | If front-desk staff resist the tablets, then they keep paper logs alongside, resulting in incomplete records and failed policy compliance | Stakeholder | 3 | 4 | 12 | Reduce | Involve 2 front-desk staff per pilot clinic in setup; 30-minute hands-on training; name a "check-in champion" per clinic | Paper logs still in use 2 weeks after go-live | Facilities lead | Per wave |
| R5 | If the vendor stores visitor data outside the UK, then we breach the data requirement, resulting in a stop on go-live (inferred) | Compliance | 2 | 5 | 10 | Avoid | Get the vendor's data residency confirmed in the contract before signing; data protection impact assessment signed off | Contract lacks a UK hosting clause | Project manager | 15 Jan |
| R6 | If the pilot reveals major workflow changes, then later waves need rework, resulting in schedule pressure (inferred) | Scope | 3 | 3 | 9 | Accept | Hold a go/no-go review after the pilot; freeze configuration changes after wave 1 | More than 5 change requests from pilot sites | Project manager | End of March |
| R7 | If the vendor consultant's 2 days a week aren't enough during rollout, then issues wait days for a fix, resulting in staff losing confidence (inferred) | Vendor | 3 | 3 | 9 | Transfer | Negotiate extra consultant days for rollout weeks in the contract; agree a response time for go-live issues | Open vendor tickets older than 2 working days | Project manager | 1 Mar |
| R8 | If tablet delivery is delayed, then the pilot can't start in March, resulting in a compressed rollout (inferred) | Vendor | 2 | 4 | 8 | Reduce | Order all 30 tablets by 20 Jan; confirm delivery date in writing | No dispatch notice by 15 Feb | Facilities lead | 15 Feb |
| R9 | If budget overruns on Wi-Fi fixes and extra consultant days, then we exceed the 10% flex, resulting in needing new approval mid-rollout (inferred) | Schedule/budget | 2 | 3 | 6 | Reduce | Hold £8,000 of the £12,000 flex for Wi-Fi and vendor days; report spend fortnightly | Committed spend passes £126,000 | Project manager | Fortnightly |

*Scores above 15: R1 (20) threatens the fixed 1 June date directly; R2 and R3 (16) would each delay more than one rollout wave, which leaves no slack before the policy date.*

### 2. Top 3 risks
**R1: Door access API.** The whole design depends on one integration that hasn't been confirmed, and the policy date can't move. This week, send the vendor a written request for API documentation and a sandbox, with a 31 January deadline.

**R2: IT engineer availability.** One shared engineer is the critical path for configuration and every rollout wave. This week, meet the service desk manager to agree rota cover for the March pilot and the April–May rollout weeks.

**R3: Wi-Fi at older clinics.** A check-in system that fails at the front door is worse than paper. This week, list the older sites and book the Wi-Fi survey for February.

### 3. Contingency plans
- **R1:** If the API isn't confirmed by 31 January, switch to the fallback: reception prints badges from the check-in app and door access is granted manually. Meets the 1 June policy for recording visitors; the integration moves to a phase 2.
- **R2:** If the engineer misses more than 2 project days in a fortnight, bring in the backup engineer and, if needed, use up to £4,000 of budget flex for a contractor on rollout days.
- **R3:** If a site fails the survey, install a 4G dongle before go-live and enable offline mode, with sync checked daily for the first week.

### 4. Assumptions to validate
- The vendor's app has an offline mode that syncs visitor records later.
- 30 tablets cover all reception points across 14 clinics, including second entrances.
- The badge printers already at clinics are compatible with the vendor's app.
- Clinics can release front-desk staff for 30 minutes of training without closing reception.
- The new access policy only requires a digital record, not a door-access integration.
