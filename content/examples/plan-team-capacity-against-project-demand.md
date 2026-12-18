## Input: team_availability
- Backend: 3 engineers, 40 h/week each. Priya on leave weeks 3–4.
- Frontend: 2 engineers, 40 h/week each.
- QA: 1 engineer, 40 h/week, but half her time goes to the support escalation rota.

## Input: project_demand
- Partner API (deadline end of week 4, in the partner contract): backend 220 h, QA 40 h. Planned evenly over weeks 1–4.
- Billing page redesign (deadline end of week 6): backend 120 h (40 h in weeks 3–4, 80 h in weeks 5–6), frontend 240 h (70 / 85 / 85 across the three fortnights), QA 60 h (20 h weeks 3–4, 40 h weeks 5–6).
- Mobile onboarding refresh (target end of week 6, flexible): frontend 150 h (50 h per fortnight), backend 40 h (20 h weeks 1–2, 20 h weeks 5–6). No QA estimate yet.

## Input: planning_horizon
Next 6 weeks, planned in fortnights

## Input: priorities
Partner API date is fixed (contractual). Billing redesign is next most important; finance wants it before the new pricing goes live. Mobile onboarding can slip. Only Priya and Sam know the partner API codebase.

## Output
### 1. Assumptions
- Focus factor: 80% of available hours (assumption: no figure given).
- 40 hours per FTE per week, as stated.
- QA has 20 h/week for project work after the support rota; the 80% focus factor applies to those 20 hours (assumption).
- Fortnights: F1 = weeks 1–2, F2 = weeks 3–4, F3 = weeks 5–6.
- Partner API demand is split evenly: 110 h backend and 20 h QA in each of F1 and F2.

**Capacity per fortnight**
- Backend: 3 × 40 × 2 × 0.8 = **192 h** (F1, F3); with Priya on leave, 2 × 40 × 2 × 0.8 = **128 h** (F2).
- Frontend: 2 × 40 × 2 × 0.8 = **128 h**.
- QA: 20 × 2 × 0.8 = **32 h**.

### 2. Capacity vs demand table

| Role | F1 (weeks 1–2) | F2 (weeks 3–4) | F3 (weeks 5–6) |
|---|---|---|---|
| Backend | 130 / 192 (68%) | 150 / 128 **OVER, 117%** | 100 / 192 (52%) |
| Frontend | 120 / 128 (94%) | 135 / 128 **OVER, 105%** | 135 / 128 **OVER, 105%** |
| QA | 20 / 32 (63%) | 40 / 32 **OVER, 125%** | 40 / 32 **OVER, 125%** |

Demand breakdown: backend F1 = 110 API + 20 onboarding; F2 = 110 API + 40 billing; F3 = 80 billing + 20 onboarding. Frontend F1 = 70 billing + 50 onboarding; F2 and F3 = 85 billing + 50 onboarding. QA F1 = 20 API; F2 = 20 API + 20 billing; F3 = 40 billing.

**Excluded from totals:** QA for the mobile onboarding refresh (no estimate).

### 3. Hotspots
1. **Backend, F2: 22 h over.** Partner API (fixed) and the start of billing backend work land in the fortnight Priya is on leave. Priya is one of only two people who know the API codebase.
2. **QA, F2–F3: 16 h over in total (8 h per fortnight).** Partner API testing overlaps billing testing, on top of the support rota.
3. **Frontend, F2–F3: 14 h over in total (7 h per fortnight).** Billing and mobile onboarding run in parallel.
4. **Unknown QA demand for mobile onboarding.** Any QA effort it needs makes hotspot 2 worse.

### 4. Options
**Hotspot 1 (backend F2)**
- *Re-sequence:* move billing's 40 h of F2 backend work into F3. F2 drops to 110 / 128 (86%); F3 rises to 140 / 192 (73%). Trade-off: billing frontend starts against mocked APIs for two weeks.
- *Move Priya's leave:* not recommended; leave is booked.

**Hotspot 2 (QA)**
- *Borrow:* 8 h per fortnight from the platform team's QA for F2–F3. Trade-off: needs their manager's agreement.
- *Reduce the support rota:* take QA off support for weeks 3–6. Trade-off: support escalations slow down.
- *Shift testing to engineers:* engineers write automated tests for billing. Trade-off: uses frontend hours that are already over.

**Hotspot 3 (frontend)**
- *Reduce scope:* move 30 h of mobile onboarding past week 6 (15 h per fortnight). F2 and F3 drop to 120 / 128 (94%). Trade-off: onboarding slips, which the priorities allow.
- *Contractor:* not worth it for 14 h.

### 5. Recommended plan

| Action | Owner role | By when | Effect on the gap |
|---|---|---|---|
| Move billing's 40 h of F2 backend work to F3 | Engineering manager | End of week 1 | Backend F2 gap closed (110 / 128) |
| Borrow 8 h per fortnight of QA from the platform team for weeks 3–6 | Engineering manager | End of week 2 | QA gap closed (40 / 40 with 8 h borrowed) |
| Move 30 h of mobile onboarding frontend work past week 6 | Product manager | End of week 1 | Frontend F2–F3 back to 94% |
| Get a QA estimate for mobile onboarding | QA engineer | End of week 1 | Removes the unknown from hotspot 4 |

### 6. Message to stakeholders
> Over the next six weeks, demand exceeds capacity in three places: backend in weeks 3–4 (22 hours, while Priya is on leave), QA in weeks 3–6 (16 hours) and frontend in weeks 3–6 (14 hours).
>
> The partner API deadline is safe if we start billing's backend work two weeks later. Billing still lands by week 6, provided we borrow 8 hours of QA per fortnight from the platform team. Mobile onboarding moves about 30 hours of work past week 6.
>
> Decisions needed by the end of week 1: approval to borrow QA time from the platform team, and agreement that mobile onboarding finishes after week 6. We also need a QA estimate for onboarding, which could add to the QA gap.
