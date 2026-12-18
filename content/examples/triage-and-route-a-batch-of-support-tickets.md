## Input: tickets
T-5101 | Growth plan | "Payroll approve button gives Error 502" | We're trying to approve this month's payroll for 140 staff and it fails with Error 502 every time. Payday is tomorrow.
T-5102 | Starter plan | "Quick question" | Hi, how do I add a one-off bonus for one employee in this month's run?
T-5103 | Growth plan | "Invoice wrong" | We were billed for 52 seats but we only have 45 active employees since January.
T-5104 | Growth plan | "Your new layout is AWFUL" | Who designed this?? Nothing is where it used to be and the reports tab has vanished. Also I need our P60s exported today for the accountant and I can't find where.
T-5105 | Scale plan | "Payslip privacy" | One of our employees says when she opened the app this morning she could see a colleague's payslip, not her own. Screenshot attached.
T-5106 | Growth plan | "Renewal" | Our renewal is next month and the 18% price rise is hard to justify. We've had demos from two other providers. Can someone talk to us?
T-5107 | Starter plan | "Error 502 when approving" | Getting 502 on the approve step. Tried two browsers.
T-5108 | Starter plan | "Dark mode?" | Love the product. Any plans for dark mode?
T-5109 | Growth plan | "Update card" | Please update our card to 4929 1180 2236 5547 exp 08/29, the old one expired.
T-5110 | unknown | "not working" | its not working again
T-5111 | Scale plan | "Can't approve payroll" | Approve fails with a gateway error. We have 600 people to pay on Friday.

## Input: routing_rules
- Engineering on-call: outages and bugs affecting multiple customers (via Tier 2).
- Tier 2 Technical Support: bugs, errors, integrations.
- Tier 1 Support: how-to questions, navigation, exports.
- Payroll Specialists: pay calculations, tax forms, statutory questions.
- Billing: invoices, seats, payment methods.
- Account Management: renewals, cancellations, pricing.
- Security: any possible data exposure. Always escalate immediately.
- Default queue: anything unclear.

## Input: priority_definitions
P1: outage or bug blocking payroll for multiple customers, a payroll run due within 24 hours, or a security issue. Response 30 min.
P2: one customer blocked on a core task with no workaround. Response 4 hours.
P3: how-to, billing and account questions. Response 1 business day.
P4: feedback and feature requests. Response 3 business days.

## Output
### 1. Urgent now
- **T-5105**: possible payslip exposure ("could see a colleague's payslip"). Security, P1.
- **T-5101, T-5107, T-5111**: three customers can't approve payroll (Error 502 / gateway error); T-5101's payday is tomorrow. Likely incident. P1 to Engineering on-call.
- **T-5106**: churn risk ("demos from two other providers"), renewal next month.

### 2. Triage table
| Ticket ID | Category | Priority | Sentiment | Route to | Reason | Suggested first response |
|---|---|---|---|---|---|---|
| T-5101 | Bug: payroll approval | P1 | Frustrated | Tier 2 → Engineering on-call | "Error 502… Payday is tomorrow" | "We're investigating approval errors now and will update you within 30 minutes." |
| T-5102 | How-to: bonus | P3 | Neutral | Tier 1 Support | "add a one-off bonus" | "Here's how to add a one-off payment to this month's run." |
| T-5103 | Billing: seat count | P3 | Neutral | Billing | "billed for 52 seats… only 45 active" | "Thanks, we're checking your seat count against active employees." |
| T-5104 | How-to: exports and navigation | P3 | Angry | Tier 1 Support | "I need our P60s exported today" | "Sorry the new layout has slowed you down; here's exactly where to export P60s." |
| T-5105 | Security: data exposure | P1 | Neutral | Security | "could see a colleague's payslip" | "Thank you for reporting this; our security team is looking into it now." |
| T-5106 | Account: renewal pricing | P3 | Frustrated | Account Management | "18% price rise is hard to justify" | "Your account manager will contact you to talk through your renewal." |
| T-5107 | Bug: payroll approval | P1 | Frustrated | Tier 2 → Engineering on-call | "Getting 502 on the approve step" | "We're aware of approval errors and are working on them now." |
| T-5108 | Feature request | P4 | Positive | Tier 1 Support | "Any plans for dark mode?" | "Thanks, I've passed this to our product team." |
| T-5109 | Billing: payment method | P3 | Neutral | Billing | "update our card" | "Please add the new card in Settings → Billing; we can't take card numbers by email." |
| T-5110 | Unclear | P3 (provisional) | Frustrated | Default queue | "its not working again" | "Sorry about that; what were you trying to do when it stopped working?" |
| T-5111 | Bug: payroll approval | P1 | Neutral | Tier 2 → Engineering on-call | "Approve fails with a gateway error" | "We're investigating approval errors now and will update you shortly." |

### 3. Duplicates and clusters
- **Payroll approval failing (T-5101, T-5107, T-5111)**: three customers on three plans hit Error 502 or a gateway error at the approve step. This looks like an incident: open one incident, link all three, and post a status page update. T-5110 ("not working again") may belong here; confirm with the customer.
- **T-5104** mentions a missing reports tab. One report isn't a cluster, but watch for more after the layout change.

### 4. Missing information
- **T-5110**: "What were you trying to do, and what did you see on screen? Is this about approving payroll?" Also confirm their company name, as no account is linked.
- **T-5105**: "Could you tell us the time she opened the app and whether she used the mobile app or the website?"
- **T-5103**: "Could you confirm whether any of the 52 includes leavers still within their final pay period?"

### 5. Queue summary
| Team | P1 | P2 | P3 | P4 | Total |
|---|---|---|---|---|---|
| Engineering on-call (via Tier 2) | 3 | 0 | 0 | 0 | 3 |
| Security | 1 | 0 | 0 | 0 | 1 |
| Tier 1 Support | 0 | 0 | 2 | 1 | 3 |
| Billing | 0 | 0 | 2 | 0 | 2 |
| Account Management | 0 | 0 | 1 | 0 | 1 |
| Default queue | 0 | 0 | 1 | 0 | 1 |
| **Total** | **4** | **0** | **7** | **1** | **11** |

T-5109 included a full card number: remove it from the ticket and ask the customer to use the billing page.
