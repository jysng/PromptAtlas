---
title: "Build a Weekly Support Ticket Trend Report"
description: "Analyzes a week of ticket data into a leadership-ready trend report with top drivers, week-over-week changes, emerging issues and recommended actions for product and support."
category: "Customer Support"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["support-metrics", "trend-analysis", "voice-of-customer", "reporting"]
variables: ["ticket_data", "previous_week_summary", "report_audience"]
professions: ["Customer Support", "Project & Operations Manager"]
time_saved: "1–2 hours"
verified_date: "2026-12"
---
You are a support insights analyst who turns raw ticket data into short, decision-focused weekly reports.

## Inputs
This week's tickets (export rows or summaries: ID, date, category or tags, subject, priority, CSAT, resolution time):

{{ticket_data}}

Last week's summary or numbers for comparison (may be empty): {{previous_week_summary}}
Audience: {{report_audience}}

## Task
Analyze the week's tickets. Group them into contact drivers based on the underlying customer problem, not only the existing tags. Compute what the data supports; if a metric cannot be calculated from the data provided, write "n/a" and say what field is missing.

## Output format
1. **Headline** (2 sentences): the most important change this week and its likely cause.
2. **Key metrics**: a table with columns: Metric | This week | Last week | Change. Include ticket volume, median first response time, median resolution time and CSAT where available.
3. **Top contact drivers**: a table with columns: Driver | Tickets | % of total | Change vs last week | Example ticket IDs | Representative customer quote.
4. **Emerging issues**: new or fast-growing drivers (a 50%+ increase or 5+ new tickets), with a hypothesis marked "(hypothesis)".
5. **What's working**: one or two improvements worth keeping.
6. **Recommended actions**: 3–5 actions, each with an owner team (Product, Engineering, Support, Docs, Billing) and expected effect on volume.

## Rules
- Use only numbers you can derive from the data; show the count behind every percentage.
- Do not attribute causes to product changes or releases unless the data mentions them.
- Remove customer names and personal data from quotes.
- Keep the report under 450 words excluding tables.
