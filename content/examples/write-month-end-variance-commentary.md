## Input: financial_data
Corbel Software Inc., November 2026 P&L ($k): Actual / Budget / Prior month (October)
Subscription revenue: 4,180 / 4,250 / 4,090
Professional services revenue: 310 / 420 / 365
Total revenue: 4,490 / 4,670 / 4,455
Hosting (cost of revenue): 520 / 470 / 505
Support staff (cost of revenue): 610 / 600 / 598
Gross margin: 3,360 / 3,600 / 3,352
Sales and marketing: 1,540 / 1,450 / 1,380
Research and development: 1,210 / 1,290 / 1,220
General and administrative: 640 / 590 / 612
Total operating expenses: 3,390 / 3,330 / 3,212
EBITDA: (30) / 270 / 140

## Input: materiality_threshold
±5% and ±$25k against budget or prior month (both conditions must be met)

## Input: business_context
- Two implementation projects (Halvorsen Freight, Mireval Clinics) slipped go-live to December at the customers' request; $95k of services revenue moves with them.
- Cloud region migration: old and new environments ran in parallel for 3 weeks in November, about $45k extra hosting. Old environment shut down 2 December.
- Annual sales kickoff was held 18–20 November instead of January as budgeted; cost $120k.
- Three budgeted senior engineering roles still open (budget $27k/month each).
- Nothing known on G&A.

## Input: audience
CFO and executive team, monthly management pack

## Output
### 1. Headline
November EBITDA was a $30k loss against a $270k budgeted profit, $300k adverse. Revenue was $4,490k, $180k (3.9%) below budget, mainly from two services projects slipping to December. Gross margin was $240k adverse because of temporary dual hosting. Operating expenses were $60k (1.8%) over budget, as the sales kickoff landed two months early. Most of the miss is timing or one-off.

Totals check: all subtotals add up (revenue 4,180 + 310 = 4,490; gross margin 4,490 − 520 − 610 = 3,360; operating expenses 1,540 + 1,210 + 640 = 3,390; EBITDA 3,360 − 3,390 = −30).

### 2. Variance table

| Line item | Actual | Budget | Variance ($) | Variance (%) | vs prior period (%) | Type | Driver |
|---|---|---|---|---|---|---|---|
| Professional services revenue | 310 | 420 | −110 A | −26.2% | −15.1% | Timing | Two go-lives moved to December ($95k); $15k to be confirmed |
| Hosting | 520 | 470 | +50 A | +10.6% | +3.0% | One-off | Dual environments during region migration (~$45k) |
| Gross margin | 3,360 | 3,600 | −240 A | −6.7% | +0.2% | Mixed | Services slip and hosting, plus subscription −$70k (below threshold) |
| Sales and marketing | 1,540 | 1,450 | +90 A | +6.2% | +11.6% | Timing | Sales kickoff held in November, budgeted in January ($120k) |
| Research and development | 1,210 | 1,290 | −80 F | −6.2% | −0.8% | Rate | Three open engineering roles |
| General and administrative | 640 | 590 | +50 A | +8.5% | +4.6% | To be confirmed | Driver to be confirmed |
| EBITDA | (30) | 270 | −300 A | −111.1% | n/m | Mixed | Sum of the above |

Variance = actual − budget. For example, services: 310 − 420 = −110, and −110 ÷ 420 = −26.2%. Costs above budget are adverse (A).

### 3. Commentary
**Professional services revenue:** $110k (26.2%) adverse. Go-lives for Halvorsen Freight and Mireval Clinics moved to December at the customers' request, deferring $95k. That should reverse in December. The remaining $15k has no identified driver and is with the services lead.

**Hosting:** $50k (10.6%) adverse. Old and new cloud regions ran in parallel for three weeks during the migration, costing about $45k extra. It's a one-off: the old environment closed on 2 December. About $5k is unexplained.

**Sales and marketing:** $90k (6.2%) adverse, and 11.6% above October. The annual sales kickoff ($120k) happened in November rather than January. That's timing; January should come in $120k under budget. Excluding the kickoff, spend was $30k below budget, which needs confirming.

**Research and development:** $80k (6.2%) favourable, close to the $81k cost of three unfilled senior engineering roles (3 × $27k). This continues each month until the roles are filled; it's a hiring risk as much as a saving.

**General and administrative:** $50k (8.5%) adverse. No driver has been identified; see the questions below.

**EBITDA:** $300k adverse. Of this, $260k comes from items with stated causes: services $95k, hosting $45k, kickoff $120k. Partly offsetting that, R&D vacancies saved $80k.

### 4. Timing items to reverse
- **Services revenue:** about $95k is expected in December, when the two projects go live.
- **Sales kickoff:** $120k favourable to the January budget.
- **Hosting:** about $45k of November cost won't recur from December.

### 5. Questions for line owners

| Line item | Question | Owner role |
|---|---|---|
| Professional services revenue | What explains the $15k beyond the two slipped projects? Are the December go-live dates confirmed? | VP Professional Services |
| Hosting | Is the remaining ~$5k overage recurring? | Head of Infrastructure |
| Sales and marketing | What drove the $30k underspend outside the kickoff, and is it timing? | VP Marketing |
| General and administrative | What drove the $50k overspend? Any one-off legal, recruitment or audit fees? | Financial Controller |
| Research and development | What are the expected start dates for the three open roles? | VP Engineering |
