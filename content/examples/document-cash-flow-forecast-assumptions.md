## Input: forecast_inputs
Fenwick & Hale Furniture Ltd (UK manufacturer). From the finance team's notes:
- Opening trade receivables £1.80m. Aged-debt collections expected from the existing ledger (£k): W1 310, W2 290, W3 280, W4 270, W5 150, W6 120, W7 90, W8 60.
- New invoicing about £300k a week from W1. Historically, 40% is paid at ~30 days, 55% at ~60 days, 5% late or doubtful.
- Supplier payment run every Friday, about £140k a week (45-day terms).
- Payroll £410k net on the last working day of the month; PAYE/NIC £150k on the 22nd for the previous month.
- Factory rent £32k on the 1st of each month.
- VAT quarter payment £185k due 7 Feb.
- Term loan repayment £60k on the 15th of each month.
- New CNC machine: £220k deposit when the order is confirmed, expected w/c 8 Feb.
- Marketing: "£45k per month accrued" in the budget.
- Undrawn revolving credit facility of £500k.
- Corporation tax: "check with tax advisor".

## Input: forecast_horizon
8 weeks, weekly (W1 = w/c 4 Jan 2027 to W8 = w/c 22 Feb 2027)

## Input: opening_cash
£1,240,000 at 4 Jan 2027

## Input: minimum_cash_buffer
£400,000 at any week end

## Output
### 1. Assumptions register

| # | Cash line | Assumption | Basis / source | Owner role | Confidence |
|---|---|---|---|---|---|
| 1 | Existing receivables | £1,570k of the £1.80m collected over W1–W8 per the weekly schedule; remaining £230k is collected after W8 or doubtful | Aged-debt schedule | Credit controller | Med |
| 2 | New invoicing receipts | £300k a week from W1; 40% (£120k) collected 4 weeks after invoice, so from W5; the 55% paid at 60 days falls after W8 | Historical pattern (assumption: 30 days = 4 weeks) | Credit controller | Med |
| 3 | Supplier payments | £140k every Friday, all 8 weeks | Payment-run history | AP lead | High |
| 4 | Payroll | £410k net on 29 Jan (W4) and 26 Feb (W8) | Payroll calendar | Payroll manager | High |
| 5 | PAYE/NIC | £150k on 22 Jan (W3) and 22 Feb (W8) | HMRC due dates | Payroll manager | High |
| 6 | Rent | £32k on 1 Feb (W5); the January payment was made before W1 (assumption) | Lease | Financial controller | High |
| 7 | VAT | £185k paid in W5, due Sun 7 Feb | VAT return | Financial controller | High |
| 8 | Loan repayment | £60k on 15 Jan (W2) and 15 Feb (W7) | Loan agreement | Treasurer | High |
| 9 | CNC deposit | £220k in W6 | Operations estimate | Operations director | Low |
| 10 | Marketing | Excluded; the input is accrual-based (see Gaps) | Budget | Marketing director | Low |

### 2. Cash timeline sketch (£k)
Formulas: Receipts = existing-ledger collections + new-invoice collections (£120k from W5). Net flow = Receipts − Payments. Closing = Opening + Net flow.

| Week | Opening cash | Receipts | Payments | Net flow | Closing cash |
|---|---|---|---|---|---|
| W1 | 1,240 | 310 | 140 (AP) | +170 | 1,410 |
| W2 | 1,410 | 290 | 200 (AP 140 + loan 60) | +90 | 1,500 |
| W3 | 1,500 | 280 | 290 (AP 140 + PAYE 150) | −10 | 1,490 |
| W4 | 1,490 | 270 | 550 (AP 140 + payroll 410) | −280 | 1,210 |
| W5 | 1,210 | 270 (150 + 120) | 357 (AP 140 + rent 32 + VAT 185) | −87 | 1,123 |
| W6 | 1,123 | 240 (120 + 120) | 360 (AP 140 + capex 220) | −120 | 1,003 |
| W7 | 1,003 | 210 (90 + 120) | 200 (AP 140 + loan 60) | +10 | 1,013 |
| W8 | 1,013 | 180 (60 + 120) | 700 (AP 140 + payroll 410 + PAYE 150) | −520 | 493 |

Corporation tax and marketing are n/a: their inputs are missing or accrual-based. Base-case low point: **£493k in W8**.

### 3. Sensitivities
1. **New-invoice collections slip 2 weeks** (the first £120k arrives in W7, not W5). W5 and W6 lose £120k each, so W6 closes at 1,003 − 240 = 763. W8: 493 − 240 = **£253k** (−£240k).
2. **Existing-ledger collections 15% lower.** 15% × £1,570k = £235.5k less across W1–W8. W8: 493 − 235.5 = **£257.5k** (−£235.5k).
3. **Supplier run 10% higher** (£154k a week). £14k × 8 = £112k. W8: 493 − 112 = **£381k** (−£112k).

### 4. Buffer check
- **Base case:** no breach. Lowest is £493k in W8, £93k above the £400k buffer.
- **Downside:** each of the three sensitivities breaches in W8 (£253k, £257.5k, £381k). The two collection scenarios breach by about £145k. W8 is the pinch point because payroll and PAYE land in the same week.

### 5. Gaps and actions
- **Corporation tax.** Ask the tax advisor whether a quarterly instalment falls in the horizon. If so, it lands on top of the W8 low point.
- **Marketing "£45k per month accrued".** This is accrual-based. Ask the marketing director for the invoice payment dates and amounts.
- **CNC deposit timing (Low confidence).** Confirm with operations. Pushing it to after W8 lifts every week from W6 by £220k.
- **The 5% doubtful debt.** Ask credit control which accounts make it up.
- **Levers if the downside appears:**
  - delay the CNC deposit (+£220k)
  - draw up to £500k on the revolving facility from W7
  - chase the largest W5–W6 debtors early

Set a decision point at the end of W5: if new-invoice receipts are below £100k that week, draw £200k before W8.
