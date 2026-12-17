---
title: "Prepare the Quarterly Board Finance Pack"
description: "Guides a finance lead from quarterly financials and KPIs to a reforecast view, board finance narrative, anticipated board questions and a final pre-read cover note."
category: "Finance"
profession: "Finance & Accounting"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["board-reporting", "reforecast", "kpis", "cash-runway"]
variables: ["quarter", "quarterly_financials", "kpi_data", "annual_plan", "management_commentary"]
time_saved: "5–7 hours"
verified_date: "2026-12"
---
## Assess performance against plan
Get an objective view of the quarter before writing anything for the board. Check the calculations against your model.
~~~prompt
You are a CFO preparing the {{quarter}} board meeting. Assess the quarter's performance.

Quarterly financials (P&L, balance sheet highlights, cash flow):
{{quarterly_financials}}

KPIs with targets:
{{kpi_data}}

Annual plan:
{{annual_plan}}

Management commentary:
{{management_commentary}}

Produce:
1. **Scorecard**: Metric | Q actual | Q plan | Variance | YTD actual | YTD plan | Status (Ahead / On plan / Behind).
2. **Cash**: closing cash, average monthly net burn for the quarter, runway in months, with calculations.
3. **Top 3 positives and top 3 concerns**, each tied to a figure.
4. **Root causes** for the largest misses, only where the commentary supports them; otherwise "to be confirmed".

Use only the figures provided and show every derived calculation.
~~~

## Build the reforecast view
Translate the quarter into a full-year outlook. The assumptions list is what the board will challenge, so make sure each is defensible.
~~~prompt
You are an FP&A lead. Using the assessment below and the annual plan, prepare a full-year reforecast view.

Assessment from the previous step:
{{previous_output}}

Annual plan:
{{annual_plan}}

Produce:
1. **Reforecast table**: Metric | Annual plan | YTD actual | Remaining-year assumption | Full-year reforecast | Variance to plan. Show how each remaining-year figure was derived.
2. **Key assumptions**: numbered, each with basis and confidence (High/Med/Low).
3. **Scenarios**: base and downside for revenue, burn and year-end cash, with the single assumption changed in the downside.
4. **Decisions implied**: e.g. hiring pace, spend cuts or fundraising timing, if the reforecast diverges from plan.

Never fabricate inputs; where an assumption has no basis in the inputs, flag it as a placeholder for management to set.
~~~

## Write the board finance narrative
Draft the finance section of the pack. Leading with the misses builds trust with the board.
~~~prompt
You are a CFO writing for a board of investors and independent directors. Write the {{quarter}} finance section using the assessment and reforecast below.

Assessment and reforecast from the previous step:
{{previous_output}}

Sections:
1. **Headline** (a full-sentence slide title) and 3 key messages.
2. **Performance vs plan** table (6–8 metrics max).
3. **What drove the quarter**: 3–5 bullets with figures.
4. **Cash and runway** with the calculation.
5. **Full-year outlook**: base vs downside, key assumptions.
6. **Risks and mitigations** table.
7. **Asks of the board**.
8. **Speaker notes** (150 words).

Under 650 words excluding tables. No new figures beyond the previous step.
~~~

## Prepare for board questions
Anticipate the hard questions and finish the pre-read cover note. Rehearse the answers marked low confidence.
~~~prompt
You are an experienced board member and former CFO. Review the board finance section below for {{quarter}}.

Board finance section from the previous step:
{{previous_output}}

Produce:
1. **Likely questions**: 8–10 questions directors will ask, ordered by likelihood, each with a suggested answer of up to 60 words using only figures in the section, and a confidence rating for the answer.
2. **Weak spots**: claims that are under-supported or numbers that may confuse, with a suggested fix.
3. **Backup slides to prepare**: up to 4, with title and content.
4. **Pre-read cover note**: email to directors (under 150 words) summarising the quarter, flagging what to read closely and what decisions will be asked for.

Be blunt about weaknesses; the goal is no surprises in the room.
~~~
