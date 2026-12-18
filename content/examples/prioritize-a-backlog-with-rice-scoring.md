## Input: product_context
Classloop, booking and payments software for independent fitness and yoga studios. 1,400 paying studios. This quarter's goal: reduce monthly studio churn from 3.1% to 2.5%. Last quarter 130 studios churned; exit survey is our best evidence on why.

## Input: backlog_items
1. Automatic waitlist promotion: when someone cancels, the next person on the waitlist gets the spot automatically. 620 studios use waitlists. ~38 support tickets a month about manual promotion. Eng estimate: 6 person-weeks.
2. Membership pause: let members pause a recurring membership for 1–3 months instead of cancelling. Named by 41 of 130 churned studios in exit surveys. About 900 studios sell recurring memberships. Estimate: 10 person-weeks.
3. Instructor payroll export: export classes taught per instructor for payroll. 210 studios currently download a raw CSV and rebuild it every month. Estimate: 4 person-weeks.
4. Dark mode for the member app. A few app store reviews ask for it. Estimate: 6 person-weeks.
5. Migrate to new payment provider API: current API is deprecated in December 2027. Estimate: 16 person-weeks.
6. Class-pack expiry reminders: email members before unused class credits expire. Sales says "lots of studios ask", no numbers. Estimate: 2 person-weeks.
7. Bulk-edit class schedule: 480 studios edited more than 10 classes one by one last quarter. Estimate: 12 person-weeks.

## Input: team_capacity
1 squad of 4 engineers for 6 weeks (24 person-weeks)

## Output
### 1. Scoring table

| Rank | Item | Reach | Impact | Confidence | Effort | RICE | One-line rationale |
|---|---|---|---|---|---|---|---|
| 1 | Membership pause | 900 | 2 | 80% | 10 | 144.0 | Directly named by 32% of churned studios; strongest churn link. |
| 2 | Automatic waitlist promotion | 620 | 1 | 100% | 6 | 103.3 | Hard usage and ticket data; removes daily admin pain. |
| 3 | Class-pack expiry reminders | 700 (est.) | 0.5 | 50% | 2 | 87.5 | Cheap, but reach and churn effect are unproven. |
| 4 | Instructor payroll export | 210 | 1 | 80% | 4 | 42.0 | Known monthly pain for a smaller group. |
| 5 | Bulk-edit class schedule | 480 | 1 | 80% | 12 | 32.0 | Real demand, but expensive for its reach. |
| 6 | Dark mode | 1,400 (est.) | 0.25 | 50% | 6 | 29.2 | Nice to have; no link to studio churn. |
| 7 | Payment provider API migration | 1,400 | 0.25 | 100% | 16 | 21.9 | No churn effect this quarter, but has a hard deadline. |

**Arithmetic for the top 3**
- Membership pause: 900 × 2 × 0.8 ÷ 10 = 144.0
- Waitlist promotion: 620 × 1 × 1.0 ÷ 6 = 103.3
- Expiry reminders: 700 × 0.5 × 0.5 ÷ 2 = 87.5

Reach for reminders is half of the 1,400 studios, assuming about half sell class packs (est.). Dark mode reach assumes every studio's members see the app (est.).

### 2. Capacity cut line
Cumulative effort: 10 → 16 → 18 → 22 → 34.

**Above the line (22 of 24 person-weeks):** Membership pause, Waitlist promotion, Expiry reminders, Payroll export.

— **cut line: 24 person-weeks** —

**Below the line:** Bulk-edit schedule, Dark mode, Payment API migration.

### 3. Judgment overrides
1. **Payment API migration: start a 2-person-week discovery spike this quarter.** It ranks last on RICE because it does nothing for churn, but missing the December 2027 deadline would stop payments for all 1,400 studios. The 2 spare person-weeks above the line cover the spike, so nothing else moves. Schedule the full 16 weeks for next quarter.
2. **Keep bulk-edit below the line, but split it.** A smaller "copy last week's schedule" version might deliver most of the value for a fraction of the effort. This is a proposed split, not a change to the scored item; re-score it once there's an estimate.

### 4. Shaky estimates
- **Membership pause, Impact.** Scored 2 because 41 of 130 churned studios named it. If the real impact is 1 (studios mention it but would have left anyway), RICE falls to 72.0 and it drops to 3rd. Firm it up: call 8–10 of those 41 studios this week and ask whether pause alone would have kept them.
- **Expiry reminders, Reach.** "Lots of studios ask" is not a number. If only 200 studios sell class packs, RICE falls to 25.0 and it goes below the line. Firm it up: query how many studios sold a class pack in the last 90 days (one SQL query).
- **Waitlist promotion, Effort.** If the 6-week estimate doubles because of payment edge cases (charging the promoted member), RICE halves to 51.7, which still ranks 3rd. Lower risk, but ask engineering about charging logic before committing.

### 5. Questions before planning
1. How many studios sold at least one class pack last quarter?
2. Of the 41 studios that named membership pause, how many cited it as their main reason for leaving?
3. Does the waitlist estimate include charging the promoted member automatically?
4. Has the payment provider confirmed the December 2027 date, and is there a penalty or grace period?
5. Can the 4 engineers work on two items in parallel, or does pause need the whole squad?
