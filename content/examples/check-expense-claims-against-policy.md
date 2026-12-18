## Input: expense_policy
Kestrel Analytics travel and expense policy (extract)
1.1 Claims must be submitted within 30 days of the expense date. Later claims need Finance Director approval.
2.1 Itemised receipts are required for every item of £25 or more.
3.1 Meals when travelling overnight: up to £40 per person per day. Alcohol is not reimbursable except under 3.2.
3.2 Client entertainment: up to £75 per head. Names and companies of all attendees required. Events over £300 in total need prior Director approval.
4.1 Hotels: up to £150 per night in London, £110 elsewhere in the UK.
4.2 Rail: standard class. First class only with prior Director approval.
5.1 Approval: line manager may approve claims up to £500 in total per claim; above £500 needs a Director.
6.1 Not reimbursable: fines and penalties, personal items, travel upgrades.
7.1 Weekend expenses need a written business justification.

## Input: expense_claims
Claims submitted 11 Dec 2026
1. R. Adeyemi | 18 Nov | Hotel | Northgate Hotel Manchester | £142.00 | 1 night, client workshop | Receipt Y | Approver: line manager
2. R. Adeyemi | 18 Nov | Meals | Brick Lane Kitchen, Manchester | £52.40 | Dinner (incl. £14.00 wine) | Receipt Y | line manager
3. R. Adeyemi | 19 Nov | Rail | Manchester–London | £186.00 | First class return | Receipt Y | line manager
4. L. Moreau | 2 Dec | Client entertainment | Tavola | £280.00 | Dinner with client team | Receipt Y | line manager
5. L. Moreau | 2 Dec | Client entertainment | Tavola | £240.00 | Dinner with client team | Receipt Y | line manager
6. L. Moreau | 29 Oct | Taxi | City Cabs | £18.00 | Office to client site | Receipt N | line manager
7. K. Brandt | 21 Nov (Sat) | Equipment | Parcelbay | £64.99 | Headphones for home working | Receipt Y | line manager
8. K. Brandt | 24 Nov | Conference | DataSummit Berlin | €320.00 | Ticket | Receipt Y | line manager
9. K. Brandt | 27 Nov | Parking | Council penalty notice | £70.00 | Parking fine at client site | Receipt Y | line manager

## Output
### 1. Summary
- **Claims reviewed:** 9 lines, from 3 employees.
- **Total value:** £1,053.39, plus €320.00 not converted (no rate provided).
- **Approve:** 2 lines, £194.40 claimed, of which £148.40 is approvable after partial disallowances.
- **Query:** 5 lines, £770.99 plus €320.00.
- **Reject:** 2 lines, £88.00.

### 2. Line-by-line review

| Claim line | Employee | Amount | Finding | Policy clause | Decision | Amount approvable |
|---|---|---|---|---|---|---|
| 1 | R. Adeyemi | £142.00 | Manchester hotel above the £110 limit outside London. £142.00 − £110.00 = £32.00 disallowed | 4.1 | Approve (partial) | £110.00 |
| 2 | R. Adeyemi | £52.40 | Wine not reimbursable. £52.40 − £14.00 = £38.40, within the £40 meal limit | 3.1 | Approve (partial) | £38.40 |
| 3 | R. Adeyemi | £186.00 | First class with no Director approval on file | 4.2 | Query | £0.00 pending |
| 4 | L. Moreau | £280.00 | No attendee names, so the per-head limit can't be checked | 3.2 | Query | £0.00 pending |
| 5 | L. Moreau | £240.00 | Same date, merchant and description as line 4. The combined £520.00 exceeds the £300 pre-approval threshold; may be one event split in two | 3.2, 5.1 | Query | £0.00 pending |
| 6 | L. Moreau | £18.00 | Under £25, so no receipt is needed. But it was submitted 43 days after the expense (29 Oct to 11 Dec) | 1.1 | Reject | £0.00 |
| 7 | K. Brandt | £64.99 | Weekend purchase with no justification. The policy doesn't cover home-working equipment | 7.1 | Query: policy unclear | £0.00 pending |
| 8 | K. Brandt | €320.00 | Euro amount with no exchange rate; can't convert | n/a | Query | Pending conversion |
| 9 | K. Brandt | £70.00 | Fines are not reimbursable | 6.1 | Reject | £0.00 |

**Approver check:** L. Moreau's claim totals £538.00 (£280.00 + £240.00 + £18.00), above the £500 line-manager limit, so it needs Director approval under 5.1. The other two claims are within the limit: R. Adeyemi £380.40; K. Brandt £134.99 plus €320.00, which must be converted before this can be confirmed.

### 3. Patterns to watch
- Two entertainment lines at the same venue on the same date (lines 4 and 5), together above the pre-approval threshold.
- Two of three employees claimed items needing prior Director approval (first class, entertainment over £300) with no approval attached. This may be an awareness issue for line managers.
- All 9 lines went to line managers, including one claim over £500.

### 4. Messages to claimants
**R. Adeyemi, line 3:** "Thanks for your claim. First-class rail needs prior Director approval under policy 4.2. Please attach that approval, or resubmit at the standard-class fare for the same journey, and we'll process it straight away. Lines 1 and 2 are approved at £110.00 and £38.40, in line with the hotel and alcohol rules."

**L. Moreau, lines 4–5:** "Thanks for these. Please add the names and companies of everyone who attended (policy 3.2) and confirm whether the two Tavola receipts were one event. If they were, the £520.00 total needs prior Director approval. Once we have both, please resubmit with Director sign-off, since the claim is over £500."

**L. Moreau, line 6:** "This £18.00 taxi was submitted 43 days after the trip, beyond the 30-day limit in policy 1.1. If there was a reason for the delay, the Finance Director can approve an exception. Reply with a short explanation and we'll pass it on."

**K. Brandt, lines 7–8:** "Could you add a short business reason for the Saturday headphone purchase (policy 7.1)? We're also checking how home-working equipment should be treated. For the €320.00 ticket, please attach the card statement showing the sterling amount charged."

**K. Brandt, line 9:** "Unfortunately, parking fines can't be reimbursed under policy 6.1, even on business travel. The rest of your claim is being processed separately."

### 5. Policy gaps
- **Home-working equipment.** Suggested wording: "Equipment for home working up to £100 per year may be claimed with line manager approval; items above this go through IT procurement."
- **Foreign currency.** Suggested wording: "Claim foreign-currency expenses at the sterling amount on your card statement, or at the company's month-end rate if paid in cash."
- **Split receipts.** Suggested wording: "Thresholds apply to the total cost of an event, however many receipts it has."
