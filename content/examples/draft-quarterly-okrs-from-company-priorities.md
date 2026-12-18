## Input: company_strategy
Quaywise sells booking and billing software to marinas (UK, France, Netherlands). 2027 annual goals:
1. Grow ARR from £3.1M to £5.0M.
2. Net revenue retention (NRR) of 110%+.
3. Make Quaywise Pay (berth payments in-app) 20% of revenue by year end.

## Input: quarter_priorities
From the Q2 leadership offsite, in no particular order: get Quaywise Pay live with more marinas, fix onboarding (takes too long), launch the French-language app, redesign the website, hire a Head of Partnerships, reduce churn in small marinas, start a customer advisory board, migrate to the new billing system, improve app store rating, run a user conference in October.

## Input: current_metrics
- ARR £3.42M (end of Q1)
- NRR 104% (trailing 12 months)
- Quaywise Pay: live at 38 of 410 marinas; 6% of revenue
- Median onboarding time: 41 days from signed contract to first live booking
- Logo churn in marinas under 100 berths: 3.1% per month; above 100 berths: 0.7%
- App store rating 3.9
- French marinas: 52 customers, all using the English app

## Input: team_structure
CEO (Imogen Clarke), CRO (Bastien Moreau: sales, partnerships), VP Product (Ravi Sethi), VP Engineering (Hanne de Vries), Head of Customer Success (Callum Reid), Head of Marketing (Siobhan Kerr), CFO (Tomasz Nowak).

## Output
### 1. Priority triage
| Priority | Decision | Reason |
|---|---|---|
| Quaywise Pay live with more marinas | Keep as objective | Directly drives annual goal 3; at 6% of revenue vs 20% target |
| Fix onboarding | Keep as objective | 41 days delays revenue and Pay adoption; drives goals 1 and 3 |
| Reduce churn in small marinas | Keep as objective | 3.1% monthly churn is the main drag on NRR (goal 2) |
| French-language app | Fold into churn objective | Serves retention of 52 French marinas; an initiative, not an outcome |
| Improve app store rating | Fold into churn objective | Symptom of the same retention problem; becomes a KR |
| Migrate to new billing system | Fold into Pay objective | Prerequisite work for Pay at scale |
| Hire Head of Partnerships | Defer (run as a normal hire) | A task, not an outcome; doesn't need a company OKR |
| Customer advisory board | Defer to Q3 | Useful, but no direct link to this quarter's goals |
| Website redesign | Defer | No evidence the site limits pipeline |
| User conference in October | Defer (plan in Q3) | Event planning, not a Q2 outcome |

### 2. OKRs
**Objective 1: Make Quaywise Pay the default way marinas get paid** (annual goal 3)
| Key result | Baseline | Target | Measured how / where | Owner |
|---|---|---|---|---|
| Marinas live on Pay | 38 | 90 | Pay admin dashboard, count with 1+ live transaction | Bastien Moreau |
| Pay share of revenue | 6% | 9% | Finance monthly revenue report | Tomasz Nowak |
| Share of berth bookings paid in-app at live marinas | baseline needed | +15 points | Payments data warehouse | Ravi Sethi |

Initiatives: migrate live Pay marinas to the new billing system; Pay switch-on offer for renewals; one-click Pay activation in admin.

**Objective 2: Get every new marina taking bookings within a month** (annual goals 1 and 3)
| Key result | Baseline | Target | Measured how / where | Owner |
|---|---|---|---|---|
| Median days from contract to first live booking | 41 | 25 | CRM contract date vs first booking event | Callum Reid |
| New marinas with Pay enabled at go-live | baseline needed | 60% | Onboarding checklist in CRM | Callum Reid |
| ARR | £3.42M | £3.85M | Finance ARR report | Bastien Moreau |

Initiatives: self-serve berth map import; templated onboarding plan by marina size; Pay setup built into onboarding.

**Objective 3: Small marinas stay and love using Quaywise** (annual goal 2)
| Key result | Baseline | Target | Measured how / where | Owner |
|---|---|---|---|---|
| Monthly logo churn, marinas under 100 berths | 3.1% | 2.0% | CS churn report | Callum Reid |
| App store rating | 3.9 | 4.3 | App Store and Play Store average | Ravi Sethi |
| Monthly churn, French marinas | baseline needed | No increase after French app launch | CS churn report, filtered by country | Siobhan Kerr |

Initiatives: launch the French-language app; small-marina health score and outreach at 60 days; fix the top 5 app review complaints.

### 3. Health metrics
- NRR stays at or above 104%.
- Logo churn in marinas over 100 berths stays at or below 0.7% per month.
- Net burn within plan (CFO to confirm the figure).
- Support first-response time does not worsen during onboarding changes (baseline needed).

### 4. Self-critique
| KR | Fails on | Fix |
|---|---|---|
| ARR £3.85M (O2) | Not owned by onboarding alone: Pay, sales and churn all move it | Keep as the lagging outcome for O1–O3 together; judge onboarding on the days-to-live KR |
| App store rating 4.3 | Gameable (prompting only happy users to rate) | Add a rule: rating prompts go to all users at the same trigger |
| French marina churn "no rise" | Not ambitious; hard to measure on 52 accounts in one quarter | Replace with "French marinas active on the French app: 0 → 40" once launch date is firm |
| Marinas live on Pay 38 → 90 | Ambitious (more than double); confidence around 60% | Keep; review at week 6 |
| Pay share of revenue 6% → 9% | Revenue lags go-lives by 1–2 months | Keep, but expect most movement in the last month |

All 9 KRs are outcomes, and every owner is a named leader.

### 5. Missing baselines
- **In-app payment share at live marinas**: Ravi's team to pull bookings vs Pay transactions for the 38 live marinas for March, by end of week one.
- **New marinas with Pay at go-live**: Callum to tag Q1 go-lives in the CRM retrospectively.
- **French marina churn**: Callum to split the last 6 months of churn by country.
- **Support first-response time**: pull from the help desk for Q1.
