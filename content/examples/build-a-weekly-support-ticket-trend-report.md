## Input: ticket_data
Pennyfold (budgeting app) help desk export, 8–14 Feb 2027. 412 tickets.
Counts by tag: Billing 96 | Login 88 | Bank sync 74 | How-to 63 | App crash 41 | Feature request 27 | Other 23
Login breakdown from subject lines: "2FA code not arriving" 52, password reset and other login 36
Bank sync: 49 of 74 mention Northshire Bank
App crash: app_version field shows 37 of 41 on Android 3.14.0
Median first response: 2h 10m. Median resolution: 19h. CSAT: 86% satisfied (158 responses)
Sample rows:
#88412 | 9 Feb | Login | "2FA code never comes" | P2 | CSAT 1 | "I've requested the code six times, nothing arrives and I can't see my budget before payday."
#88519 | 10 Feb | App crash | "Crashes on open" | P2 | – | "Since the update it closes as soon as I open it. Pixel 7."
#88603 | 11 Feb | Bank sync | "Northshire not updating" | P3 | CSAT 2 | "My Northshire account hasn't synced since Tuesday."
#88710 | 12 Feb | Billing | "Charged twice?" | P3 | CSAT 5 | "Thanks, the proration explanation made sense."
Support log: new billing macro "Annual plan proration" in use from 1 Feb.

## Input: previous_week_summary
1–7 Feb: 351 tickets. Billing 101, Login 39 (of which 2FA 8), Bank sync 70, How-to 68, App crash 12, Feature request 31, Other 30. Median first response 1h 50m, median resolution 16h, CSAT 89%.

## Input: report_audience
Head of Product, Head of Support, Engineering leads

## Output
### Headline
Ticket volume rose 17.4% (351 to 412), driven by 2FA codes not arriving (8 to 52) and Android app crashes (12 to 41). 37 of the 41 crashes are on Android 3.14.0, and Northshire Bank accounts for 49 of 74 sync failures.

### Key metrics
| Metric | This week | Last week | Change |
|---|---|---|---|
| Ticket volume | 412 | 351 | +61 (+17.4%) |
| Median first response time | 2h 10m | 1h 50m | +20m |
| Median resolution time | 19h | 16h | +3h |
| CSAT | 86% (n=158) | 89% | −3 pts |

### Top contact drivers
| Driver | Tickets | % of total | Change vs last week | Example ticket IDs | Representative customer quote |
|---|---|---|---|---|---|
| Billing questions | 96 | 23.3% (96/412) | −5 (−5.0%) | #88710 | "The proration explanation made sense." |
| Bank sync failures | 74 | 18.0% (74/412) | +4 (+5.7%) | #88603 | "My Northshire account hasn't synced since Tuesday." |
| How-to | 63 | 15.3% (63/412) | −5 (−7.4%) | n/a (no sample row) | n/a |
| 2FA code not arriving | 52 | 12.6% (52/412) | +44 (+550%) | #88412 | "I've requested the code six times, nothing arrives." |
| App crash on open | 41 | 10.0% (41/412) | +29 (+242%) | #88519 | "It closes as soon as I open it." |
| Password reset and other login | 36 | 8.7% (36/412) | +5 (+16.1%) | n/a | n/a |
| Feature requests | 27 | 6.6% (27/412) | −4 (−12.9%) | n/a | n/a |
| Other | 23 | 5.6% (23/412) | −7 (−23.3%) | n/a | n/a |

### Emerging issues
- **2FA codes not arriving** (52, up from 8). Customers are locked out entirely, which makes this the highest-impact driver. The SMS delivery provider may be failing for some networks (hypothesis); the export has no carrier field to confirm.
- **App crash on open** (41, up from 12). 37 of 41 (90%) are on Android 3.14.0, so the crash is likely specific to that version (hypothesis).
- **Northshire Bank sync**: 49 of 74 sync tickets (66%). Last week's export didn't split by bank, so we can't tell if this is new.

### What's working
- Billing tickets fell 5% (101 to 96), and the sample billing ticket scored CSAT 5 after the agent used the new "Annual plan proration" macro. One rating is not proof; worth tracking billing CSAT separately next week.

### Recommended actions
1. **Engineering**: check SMS delivery logs for 2FA and add an email or authenticator fallback. Expected effect: most of the 44 extra 2FA tickets.
2. **Engineering**: investigate crashes on Android 3.14.0 and consider pausing the rollout. Could remove up to 37 tickets a week.
3. **Support**: publish a status banner and macro for 2FA and Northshire sync so agents can close duplicates faster and bring first response back under 2 hours.
4. **Product**: contact Northshire Bank's connection provider about the sync failures (49 tickets).
5. **Support**: add carrier and bank fields to the ticket form so next week's report can confirm these hypotheses.

Note: first response and resolution times are medians across all tickets; the export doesn't allow splitting them by driver.
