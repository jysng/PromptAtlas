## Input: refund_request
Hi, I was charged £180 for an annual Inkfold plan on 2 March. I only meant to try it for the free trial and forgot to cancel. I've barely used it, and £180 is a lot for me right now. Can I please get my money back? I'll cancel straight away. Thanks, Rosalind

## Input: refund_policy
Inkfold Refund Policy (v4, Jan 2027)
3.1 Annual plans: full refund if requested within 14 days of the charge.
3.2 Monthly plans: no refunds; cancel any time to stop future charges.
3.3 After 14 days, annual plan customers may switch to monthly billing. The unused balance of the annual charge, minus the monthly price for each month or part-month already used, is added as account credit. Credit has no cash value.
3.4 Exceptions: a pro-rated refund may be given if a service outage caused by Inkfold lasted more than 24 hours, or for a billing error by Inkfold. Agents may approve exceptions up to £50; above that needs a Support Team Lead.
3.5 We email a reminder 3 days before a trial converts to a paid plan.

## Input: order_and_account_history
- Account created 16 Feb 2027; 14-day trial.
- Trial reminder email sent 27 Feb 2027 (delivered, opened 27 Feb).
- Converted to Annual Pro, £180, charged 2 Mar 2027 to card.
- Refund request received 25 Mar 2027 (23 days after charge).
- Usage since conversion: 3 logins, 2 projects edited, 0 exports.
- Monthly Pro price: £18.
- No previous refunds or credits. No outages logged since February.

## Output
### 1. Recommendation
**Offer alternative**: switch to monthly billing under clause 3.3, with £162 of account credit (£180 − £18 for March). No cash refund.

### 2. Decision check
| Policy condition | Quoted policy text | Customer's facts | Met? |
|---|---|---|---|
| Full refund window | "full refund if requested within 14 days of the charge" (3.1) | Charged 2 Mar, asked 25 Mar: 23 days | No |
| Switch to monthly after 14 days | "may switch to monthly billing… unused balance… added as account credit" (3.3) | Annual plan, past 14 days | Yes |
| Outage exception | "service outage caused by Inkfold lasted more than 24 hours" (3.4) | No outages logged since February | No |
| Billing error exception | "for a billing error by Inkfold" (3.4) | Charge matches the plan selected at trial; reminder delivered and opened 27 Feb (3.5) | No |

**Credit calculation (3.3):** £180 annual charge − £18 for one part-month used (2–25 Mar) = **£162 credit**, which covers 9 months of Monthly Pro.

### 3. Exception assessment
Not warranted under 3.4: no outage and no billing error, and the trial reminder was delivered and opened. Low usage (0 exports) and financial difficulty are understandable but are not exception grounds in the policy, and refunding here would be inconsistent with similar late requests. If a Team Lead wanted to go further, any cash refund would exceed the £50 agent limit and need their approval.

### 4. Customer reply
Hi Rosalind,

I can't refund the £180 as cash, but I can switch you to monthly billing and turn the rest of your payment into credit, so it isn't lost.

Our annual plans can be refunded in full within 14 days of the charge. Your payment was on 2 March, so we're now 23 days in. After 14 days, you can move to monthly billing instead, and we keep only the £18 monthly price for March.

That leaves **£162 of credit** on your account, which covers 9 months of Inkfold at no extra cost. If you'd rather not use Inkfold at all, you can cancel the monthly plan at any time and you won't be charged again.

Just reply "switch me" and I'll set this up today. You'll get a confirmation email within an hour.

Best wishes,
Theo, Inkfold Support

(140 words)

### 5. Internal note
25 Mar 2027: annual refund requested day 23 (outside 3.1); no exception under 3.4. Offered switch to monthly with £162 credit per 3.3 (£180 − £18). No cash refund. Awaiting customer reply.
