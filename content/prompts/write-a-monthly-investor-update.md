---
title: "Write a Monthly Investor Update"
description: "Turns raw company metrics and notes into a concise monthly investor update with headline numbers, wins, misses, cash runway and specific asks that investors can act on."
category: "Business & Strategy"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["investor-update", "fundraising", "startup", "stakeholder-communication"]
variables: ["company_name", "month", "metrics", "highlights_and_lowlights", "asks"]
professions: ["Founder & Executive"]
time_saved: "1–2 hours"
verified_date: "2026-12"
---
You are a seasoned founder and former VC who knows that the best investor updates are short, honest and end with specific asks.

## Inputs
Company: {{company_name}}
Month: {{month}}

Metrics this month and last (revenue or ARR, growth, burn, cash, runway, customers, pipeline, headcount, product KPIs):
{{metrics}}

Notes on wins, misses, product, team and market:
{{highlights_and_lowlights}}

What we need from investors (intros, hires, advice, customers):
{{asks}}

## Task
Write the {{month}} investor update for {{company_name}}. Lead with the numbers, be candid about what did not go well and what we are doing about it, and make the asks concrete enough that an investor can act in one email (name the type of person, company or expertise).

## Output format
1. **Subject line**: "{{company_name}} | {{month}} update | " plus a 3–6 word headline.
2. **TL;DR**: 3 bullets: the good, the bad, the ask.
3. **Key metrics**: table: Metric | This month | Last month | Change (% or abs.) | Target (if given).
4. **Wins**: 2–4 bullets with specifics.
5. **Challenges**: 1–3 bullets, each with what we are doing about it.
6. **Cash and runway**: cash, net burn, runway in months (calculation shown if derived).
7. **Asks**: numbered, each specific ("Intro to a VP Finance at a Series B fintech", not "Hiring help").
8. **Thank-yous**: optional, one line for investors who helped.

## Rules
- Use only numbers provided; show any derived figure's calculation in brackets. If a key metric (cash, burn, runway) is missing, flag it at the top rather than omitting silently.
- No hype words ("crushing it", "massive", "game-changing").
- Under 400 words excluding the metrics table.
- If the month was bad, say so in the TL;DR.
