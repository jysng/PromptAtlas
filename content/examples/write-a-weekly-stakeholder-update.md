## Input: project_name
Self-serve refunds

## Input: audience
VP Customer Experience, Head of Finance Operations and the support team leads. They care about refund ticket volume, fraud exposure, and whether the launch date holds.

## Input: raw_updates
- refund form + eligibility rules done, merged. QA found 2 bugs in partial refunds (multi-item orders), fixing, Dev says done Wed
- beta: live for 5% of customers since last Thu. 312 self-serve refunds processed, 0 fraud flags
- refund tickets (beta group): 41 this week vs 96 avg/week before
- avg time to refund in beta 4 min vs 2.3 days via support
- payments provider webhook for card refunds failing ~3% of the time, retries work but some customers see "pending" for a day. Ravi chasing provider, no ETA from them
- finance wants a daily refund report before 100% rollout, not started, nobody assigned yet
- legal reviewed T&Cs wording, approved Mon
- target: 100% rollout 20 Jan, goal cut refund tickets 50%

## Input: goals_and_dates
100% rollout by 20 January 2027. Goal: reduce refund-related support tickets by 50% within 30 days of full rollout.

## Output
**Subject line:** [Self-serve refunds] Weekly update: At risk - beta working, daily finance report not started

1. **Status: At risk.** The beta is meeting its goals, but the daily refund report Finance needs before full rollout has no owner yet, which puts 20 January in doubt.

2. **TL;DR**
- In the beta (5% of customers), refund tickets fell 57% and refunds take 4 minutes instead of 2.3 days.
- 20 January is at risk: Finance's daily refund report is required before full rollout and hasn't started.
- Decision needed: who builds the report, by Wednesday.

3. **Progress this week**
- 312 customers refunded themselves in the beta, with no fraud flags.
- Legal approved the terms wording on Monday.
- Refund form and eligibility rules are complete.

4. **Metrics**

| Metric | This week | Last week | Target |
|---|---|---|---|
| Refund tickets (beta group) | 41 | 96 (weekly average before beta) | −50% |
| Time to refund | 4 min | 2.3 days (via support) | — |
| Fraud flags | 0 | — | — |

5. **Risks and blockers**

| Risk | Impact on date or goal | Mitigation | Owner |
|---|---|---|---|
| Daily refund report not started | Blocks 100% rollout on 20 Jan | Assign an owner this week | Unassigned |
| Card refund confirmations fail ~3% of the time; customers see "pending" for up to a day | Could create "where's my refund" tickets at full rollout | Retries work; escalating with the payments provider (no ETA) | Ravi |
| Partial refunds on multi-item orders have 2 bugs | Small; fix due Wednesday | Hold rollout until fixed and retested | Engineering |

6. **Decisions or help needed**
1. **Head of Finance Operations and VP Customer Experience:** agree who builds the daily refund report, by Wednesday. Without it, the new rollout date is unknown.

7. **Next week**
- Fix and retest partial refunds.
- Agree report requirements with Finance.
- Push the provider for a webhook fix date.

Missing from notes: owner and scope for the daily refund report.
