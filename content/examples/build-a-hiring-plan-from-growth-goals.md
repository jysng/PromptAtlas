## Input: growth_goals
Tallyhouse (stock and ordering software for independent restaurants), plan for Jan–Dec 2027:
- Grow ARR from £2.4M to £4.2M.
- Ship two-way integrations with the two biggest UK accounting platforms by end of Q2 (top reason for lost deals).
- Launch in Ireland in Q3 with 60 paying sites by year end.
- SOC 2 Type I by end of Q2 (needed for two restaurant groups in the pipeline).

## Input: current_team
22 people. CEO, CTO. Engineering: 1 EM, 6 engineers (2 senior), 1 QA. Product: 1 PM, 1 designer. Sales: 3 AEs, 1 SDR. Customer success: 3 CSMs (about 52 accounts each). Marketing: 2. Ops and finance: 1. No one owns security or compliance. Open role: none.

## Input: budget_and_runway
£7.2M cash on 1 Jan 2027. Net burn £260k/month. Board wants at least 12 months of runway at the end of 2027 without raising.

## Input: role_cost_assumptions
Fully loaded annual (salary, employer NI, pension, benefits, amortised recruiting fees):
- Senior engineer £115k
- Mid engineer £90k
- Account executive £95k (at on-target earnings)
- SDR £55k
- CSM £65k
- Security/compliance contractor £600/day
No figure yet for a data engineer.

## Output
### 1. Bottleneck analysis
| Milestone | What blocks it today | Fix |
|---|---|---|
| Accounting integrations by Q2 | 2 senior engineers are on the core product; no capacity | Hire (2 senior engineers) |
| ARR to £4.2M | 3 AEs are at capacity; pipeline from integration-blocked deals will reopen in Q3 | Hire (1 AE), then SDR if pipeline lags |
| Ireland, 60 sites | No one selling there | Hire (1 AE, Ireland-focused), not a country manager yet |
| SOC 2 Type I by Q2 | No owner | Contractor (40 days) plus a compliance automation tool |
| Retention as accounts grow | CSMs at about 52 accounts each | Hire when load passes 60 (contingent) |

### 2. Hiring plan
Assumptions: time to hire 10–12 weeks for engineers and 8 weeks for AEs (assumption); ramp 2 months for engineers and 4 months for AEs (assumption). In-year cost = annual × months employed ÷ 12.

| Priority | Role | Level | Start | Milestone | Annual cost | In-year cost | Type |
|---|---|---|---|---|---|---|---|
| 1 | Integrations engineer | Senior | Mar (Q1) | Integrations | £115k | £115k × 10/12 = £95.8k | Must-have |
| 2 | Integrations engineer | Senior | Apr (Q2) | Integrations | £115k | £115k × 9/12 = £86.3k | Must-have |
| 3 | Account executive (UK) | Mid | Apr (Q2) | ARR | £95k | £95k × 9/12 = £71.3k | Must-have |
| 4 | Account executive (Ireland) | Mid | Jul (Q3) | Ireland | £95k | £95k × 6/12 = £47.5k | Must-have |
| 5 | CSM | Mid | Jul (Q3) | Retention | £65k | £65k × 6/12 = £32.5k | Contingent |
| 6 | SDR | Junior | Jul (Q3) | ARR | £55k | £55k × 6/12 = £27.5k | Contingent |
| 7 | Product engineer | Mid | Oct (Q4) | ARR (roadmap) | £90k | £90k × 3/12 = £22.5k | Contingent |
| – | Data engineer | – | – | – | Cost missing | Excluded | Flagged |

SOC 2 contractor: 40 days × £600 = **£24k**, Feb–May.

### 3. Cost and runway impact
**In-year cost**
- Must-have hires: 95.83 + 86.25 + 71.25 + 47.5 = **£300.8k**
- Contingent hires: 32.5 + 27.5 + 22.5 = **£82.5k**
- Contractor: £24k

**Added monthly burn at quarter end** (annual ÷ 12, all roles hired)
- Q1: £9.6k (1 senior engineer)
- Q2: £9.6k + £9.6k + £7.9k = £27.1k
- Q3: £27.1k + £7.9k + £5.4k + £4.6k = £45.0k
- Q4: £45.0k + £7.5k = **£52.5k** (must-have only: £35.0k)

**Runway at end of 2027** (assumes underlying net burn stays at £260k; revenue growth would improve this)
- No hires: (£7,200k − 12 × £260k) ÷ £260k = £4,080k ÷ £260k = **15.7 months**
- Must-have + contractor: (£4,080k − £300.8k − £24k) ÷ (£260k + £35.0k) = £3,755k ÷ £295k = **12.7 months**. Meets the 12-month floor.
- All roles: (£4,080k − £383.3k − £24k) ÷ £312.5k = £3,673k ÷ £312.5k = **11.8 months**. Below the floor unless contingent hires are funded by revenue gains, hence the triggers.

### 4. Triggers
- **CSM**: average accounts per CSM above 60 for a full month, or gross revenue retention under 92%.
- **SDR**: qualified pipeline under 3× the next quarter's new-ARR target by end of Q2.
- **Product engineer**: ARR at or above £3.3M by 30 Sep and integrations shipped.

### 5. Org chart sketch (end of 2027)
- CEO
  - CTO
    - Engineering manager: 6 engineers, QA, 2 integrations engineers, product engineer (contingent)
    - PM, designer
  - Head of sales (CEO covers until ARR passes £3.5M): 5 AEs, 1–2 SDRs
  - CS lead (promote from current CSMs): 3–4 CSMs
  - Marketing (2), ops and finance (1)

### 6. Risks
- **Integrations engineers**: too late and the Q2 milestone and the two blocked enterprise deals slip; too early is low risk because core product has backlog.
- **UK AE**: hiring before integrations ship means a ramping AE with nothing new to sell; April start plus 4-month ramp lands as integrations go live.
- **Ireland AE**: hiring before SOC 2 and integrations are done would stretch support; July start fits.
- **Recruiting capacity**: 4 hires in Q1–Q3 with no recruiter; budget an agency for the engineers (already in the loaded cost).
- **Span of control**: the EM would have 10 reports; plan a tech lead for integrations.

### 7. First 30 days
- **Senior integrations engineer #1**: has shipped and maintained third-party accounting or payments integrations end to end.
- **Senior integrations engineer #2**: same profile, stronger on sync reliability and error handling.
- **Account executive (UK)**: has sold SaaS to hospitality operators and closed 15+ small deals a quarter.
