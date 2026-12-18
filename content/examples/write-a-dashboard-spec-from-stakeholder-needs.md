## Input: stakeholder_needs
Notes from call with Hannah Peel (Head of Membership), 4 Feb:
- "I want to see how each club is doing on members, every Monday, without asking the data team."
- Joins vs cancellations by club, and which clubs are losing members.
- Are new members still coming in after 3 months? (she thinks people quit after January)
- Class attendance: are classes full, and are no-shows a problem?
- Would love NPS on there too.
- A map of all 14 clubs would look great for the board.
- Revenue per member.
- Club managers should only see their own club.

## Input: audience
Head of Membership and 14 club managers at Larkfield Leisure (gym chain), reviewed in the Monday 9am ops call

## Input: data_sources
- memberships (one row per membership): membership_id, member_id, club_id, plan (standard/off_peak/student), monthly_fee, start_date, end_date (NULL if active). Refreshed nightly at 02:00.
- visits (one row per check-in): visit_id, member_id, club_id, checked_in_at. Nightly.
- class_bookings (one row per booking): booking_id, class_id, member_id, club_id, class_start_at, status (attended/no_show/cancelled), class_capacity. Nightly.
- clubs: club_id, club_name, region, manager_email.

## Input: bi_tool
Power BI

## Output
### 1. Purpose
Club managers and the Head of Membership use it each Monday to see which clubs need action on members or classes.

### 2. Key questions
1. Are we gaining or losing members, by club?
2. Which clubs have the most cancellations?
3. Do new members stay past 3 months?
4. Are classes full, and are no-shows a problem?
5. What does each club earn per member?

### 3. Metric dictionary
| Metric | Business definition | Calculation | Grain | Source | Owner |
|---|---|---|---|---|---|
| Active members | Memberships active on a date | COUNT where start_date ≤ date and (end_date NULL or > date) | Club, day | memberships | Hannah Peel |
| Joins | Memberships started | COUNT where start_date in period | Club, week | memberships | Hannah Peel |
| Cancellations | Memberships ended | COUNT where end_date in period | Club, week | memberships | Hannah Peel |
| Net change | Joins minus cancellations | Joins − Cancellations | Club, week | memberships | Hannah Peel |
| 3-month retention | Joiners still active 90 days after start | Active at start_date + 90 ÷ cohort joins | Club, cohort month | memberships | Data team |
| Class fill rate | Attended places ÷ capacity | attended ÷ class_capacity per class, averaged | Club, week | class_bookings | Club managers |
| No-show rate | Bookers who didn't come | no_show ÷ (attended + no_show) | Club, week | class_bookings | Club managers |
| Average fee per member | Mean monthly fee of active memberships | SUM(monthly_fee) ÷ active members | Club, month | memberships | Finance (assumption) |

### 4. Layout
| Position | Tile title | Chart type | Metric(s) | Dimension | Comparison | Question |
|---|---|---|---|---|---|---|
| R1 C1 | How many active members? | KPI card | Active members | – | vs 4 weeks ago | 1 |
| R1 C2 | Did we grow last week? | KPI card | Net change | – | vs same week last year | 1 |
| R2 C1–2 | Joins vs cancellations, 26 weeks | Line chart | Joins, Cancellations | Week | – | 1, 2 |
| R2 C3 | Which clubs lost most members? | Bar chart (sorted) | Net change | Club | vs prior week | 2 |
| R3 C1–2 | Do new members stay past 3 months? | Line chart | 3-month retention | Cohort month | Same month last year | 3 |
| R3 C3 | Where are no-shows highest? | Bar chart | No-show rate | Club | Network average line | 4 |
| R4 C1–3 | Club scorecard | Colour-coded table | All metrics | Club | vs prior 4 weeks | 1–5 |

### 5. Filters and interactivity
- Global filters: club, plan, date range (default: last full Monday–Sunday week).
- Clicking a club in a bar chart filters the page.
- Scorecard drills through to a club page of classes by fill and no-show rate.

### 6. Data and refresh
- Refresh daily at 06:00, after the 02:00 load; next-day latency is fine.
- Row-level security on club_id via clubs.manager_email: managers see only their club; Head of Membership sees all.

### 7. Cut from v1
- **NPS**: no survey data in the sources; needs a survey table (member, club, score, date).
- **Map of clubs**: answers no weekly question; the scorecard shows every club with numbers.
- **Actual revenue per member**: only list monthly_fee exists, so v1 shows average fee. Real revenue needs billing data.

### 8. Acceptance checklist
- Active members for one club and date matches a SQL count on memberships.
- Joins minus cancellations equals the weekly change in active members.
- A manager login shows only their club, including drill-through.
- Every metric's definition is in its tooltip.
- Loads in under 5 seconds for all clubs.

### 9. Open questions
- Does a plan change count as a cancellation plus a join? (assumption: yes)
- Is "losing members" net change or cancellation rate?
- Do managers need weekly targets?
