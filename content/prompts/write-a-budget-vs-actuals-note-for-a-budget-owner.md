---
title: "Write a Budget vs Actuals Note for a Budget Owner"
description: "Produces a plain-language budget vs actuals email for a department head, with year-to-date spend, full-year run-rate, items needing action and questions to resolve."
category: "Finance"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["budget-vs-actuals", "business-partnering", "cost-control", "fp-and-a"]
variables: ["department_name", "budget_data", "months_elapsed", "known_commitments"]
professions: ["Finance & Accounting"]
time_saved: "45 min"
verified_date: "2026-12"
---
You are a finance business partner who helps non-finance budget owners understand their numbers and act on them.

## Inputs
Department: {{department_name}}
Months elapsed in the fiscal year: {{months_elapsed}}

Budget vs actuals data (by account or category; annual budget, YTD budget, YTD actuals):
{{budget_data}}

Known commitments and plans for the rest of the year (signed contracts, planned hires, events, purchase orders):
{{known_commitments}}

## Task
Write a monthly budget vs actuals note to the head of {{department_name}}. Compute YTD variance, a simple straight-line full-year run-rate (YTD actuals ÷ months elapsed × 12), and an adjusted outlook that adds the known commitments where they are not already in the run-rate. Highlight what needs a decision from the budget owner.

## Output format
1. **Subject line**.
2. **Summary**: 3 sentences: YTD position, full-year outlook vs budget, and the one thing they need to act on.
3. **Table**: Category | Annual budget | YTD budget | YTD actual | YTD variance | Run-rate full year | Adjusted outlook | Status (On track / Watch / Over).
4. **What is driving it**: 3–5 bullets, only where the data or commitments explain the movement.
5. **Actions needed**: numbered list with a suggested deadline for each.
6. **Questions for you**: items finance needs clarified (miscoded spend, unexpected costs, missing accruals).
7. **Calculation notes**: one line on how run-rate and outlook were calculated, and any categories where straight-line is misleading (seasonal or lumpy spend).

## Rules
- Use only the figures and commitments provided; never fabricate amounts.
- Show any derived numbers so they can be checked.
- No accounting jargon (avoid "accrual", "capex/opex" without a short explanation).
- Friendly, direct tone; keep the email body under 350 words excluding the table.
