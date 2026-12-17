---
title: "Close the Month and Explain the Numbers"
description: "Takes a finance team from a trial balance through close review, variance analysis and management commentary to a ready-to-send month-end summary for leadership."
category: "Finance"
profession: "Finance & Accounting"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["month-end-close", "variance-analysis", "management-reporting", "fp-and-a"]
variables: ["period", "trial_balance_vs_budget", "close_notes", "materiality_threshold"]
time_saved: "4–6 hours"
verified_date: "2026-12"
---
## Review the close for red flags
Scan the month's numbers for anything that looks wrong before writing commentary. Resolve or book the flagged items first; then rerun with the corrected numbers if anything changed.
~~~prompt
You are a financial controller doing a pre-commentary review of the {{period}} close.

Trial balance or P&L vs budget and prior month:
{{trial_balance_vs_budget}}

Close notes (accruals booked, reclasses, known one-offs, outstanding items):
{{close_notes}}

Produce:
1. **Integrity checks**: do subtotals and totals add up? Flag any difference with the arithmetic.
2. **Red-flag table**: Line item | Observation (unusual swing, sign flip, zero balance where spend is expected, prior-month reversal not seen) | Possible cause | Action (Check accrual / Reclass / Confirm with owner) | Priority.
3. **Missing accruals or prepayment releases** suggested by the pattern of the numbers, labelled as hypotheses to verify.
4. **Ready for commentary?** Yes / Yes with caveats / No, with the reason.

Use only the figures provided. Do not propose journal amounts that are not supported by the data.
~~~

## Analyse the variances
Quantify and classify material variances. Confirm drivers marked "to be confirmed" with line owners before the next step.
~~~prompt
You are a senior FP&A analyst. Using the close review below and the numbers for {{period}}, analyse variances that exceed the materiality threshold of {{materiality_threshold}}.

Close review from the previous step:
{{previous_output}}

Numbers:
{{trial_balance_vs_budget}}

Close notes:
{{close_notes}}

Produce:
1. **Variance table**: Line item | Actual | Budget | Variance ($, %) | vs prior month (%) | Favourable/Adverse | Type (volume, price/rate, timing, one-off, permanent) | Driver.
2. **Bridge**: budget operating profit to actual operating profit in 4–7 steps, with each step's amount and a check that the steps sum to the total.
3. **Timing items** expected to reverse next month.
4. **Drivers to confirm**: Line item | Question | Owner role.

Show calculations. Write "Driver to be confirmed" where the notes do not explain a variance; never guess.
~~~

## Write the management commentary
Turn the analysis into commentary for the management pack. Read it once against the numbers to confirm every figure matches.
~~~prompt
You are a finance manager writing the {{period}} management commentary.

Variance analysis from the previous step (with any driver confirmations added):
{{previous_output}}

Write:
1. **Headline**: 2–3 sentences on revenue, margin, operating costs and profit vs budget.
2. **Commentary by area**: revenue, cost of sales, each major opex area: max 60 words each, covering what moved, by how much, why, and whether it recurs.
3. **Full-year implications**: does the month change the forecast? State only what the analysis supports.
4. **Items for leadership attention**: up to 3.

Plain language, favourable/adverse stated explicitly, no figures that are not in the analysis, under 450 words.
~~~

## Send the month-end summary
Produce the short email to the CEO and leadership team. It should be readable in under two minutes.
~~~prompt
You are the head of finance. Write the {{period}} month-end summary email to the CEO and leadership team, based on the commentary below.

Management commentary from the previous step:
{{previous_output}}

Include:
1. **Subject line**.
2. **Three-line summary**: result vs budget, main driver, outlook.
3. **Key numbers table**: Revenue | Gross margin % | Opex | Operating profit | Cash (only those available), each with actual, budget and variance.
4. **What needs your attention**: up to 3 bullets with a requested action and date.
5. **Next steps from finance**.

Under 250 words excluding the table. No new figures, no jargon, and if a driver is still unconfirmed, say so.
~~~
