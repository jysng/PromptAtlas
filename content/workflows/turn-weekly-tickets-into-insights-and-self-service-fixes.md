---
title: "Turn Weekly Tickets Into Insights and Self-Service Fixes"
description: "Converts a week of support tickets into contact-driver clusters, a leadership trend report, a help center article for the top driver and a product feedback brief."
category: "Customer Support"
profession: "Customer Support"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["voice-of-customer", "trend-analysis", "knowledge-base", "product-feedback"]
variables: ["ticket_export", "previous_week_summary", "product_name"]
time_saved: "3–4 hours"
verified_date: "2026-12"
---
## Cluster tickets into contact drivers
Group the week's tickets by the underlying customer problem. Spot-check a few clusters against the raw tickets before reporting.
~~~prompt
You are a support insights analyst. Cluster this week's tickets for {{product_name}} by the underlying customer problem, not just existing tags.

Ticket export (ID, date, tags, subject, message excerpt, priority, CSAT, resolution time):
{{ticket_export}}

Produce:
1. **Driver table**: Driver | Ticket count | % of total | Example IDs | Representative quote (personal data removed) | Self-service fixable? (Yes/No/Partly).
2. **Unclustered tickets**: IDs that fit no driver.
3. **Possible incidents**: clusters with a sudden spike or shared error message.
4. **Data quality notes**: missing fields or inconsistent tags that limit the analysis.

Show counts behind every percentage. Do not invent tickets or numbers.
~~~

## Write the weekly trend report
Turn clusters into a short report for leadership. Add context on any release or outage the data can't show.
~~~prompt
You are a support insights analyst writing for support and product leadership. Using the driver analysis below, write this week's trend report.

Driver analysis from the previous step:
{{previous_output}}

Last week's summary (may be empty): {{previous_week_summary}}

Produce (under 450 words excluding tables):
1. **Headline**: the most important change in 2 sentences.
2. **Key metrics**: Metric | This week | Last week | Change (volume, median first response, median resolution, CSAT where available; "n/a" if not derivable).
3. **Top 5 drivers** with week-over-week change.
4. **Emerging issues**, labeled "(hypothesis)" for any cause.
5. **Recommended actions**: 3–5, each with an owner team and expected volume impact.

Use only derivable numbers.
~~~

## Write the help center article for the top driver
Deflect future contacts on the biggest self-service-fixable driver. Paste 3–5 resolved tickets for that driver below the report so the steps are grounded.
~~~prompt
You are a knowledge base manager for {{product_name}}. From the trend report below, pick the highest-volume driver marked self-service fixable and write a help center article for it.

Trend report from the previous step, followed by resolved tickets for the chosen driver:
{{previous_output}}

Produce:
1. **Article**: title as the customer's question, one-line summary, "Before you start", numbered steps (one action each, exact UI labels), "Still not working?" with when to contact support, and 3–6 search keywords.
2. **Agent macro** (under 120 words) linking to [article link].
3. **Deflection estimate**: tickets per week this could prevent, with your reasoning.

Use only steps confirmed by the resolved tickets; write "[confirm label]" where unclear. Under 400 words for the article.
~~~

## Brief the product team
Escalate the drivers that self-service can't fix. Share it in your product feedback channel or triage meeting.
~~~prompt
You are a voice-of-customer lead. Using the trend report and article work below, write a product feedback brief for {{product_name}}'s product team.

Previous output (trend report and help article):
{{previous_output}}

Produce (under 350 words):
1. **Top 3 product-fixable drivers**: for each, the customer problem, weekly ticket volume, a representative quote, and the support cost (tickets x median handle time if available, otherwise "n/a").
2. **Suggested fixes**: one or two options per driver (UI copy, validation, default setting, bug fix), labeled "(suggestion)".
3. **What support is already doing** (article, macro) and its limits.
4. **Ask**: the decision or prioritization we need, and by when.

Customer problems first, solutions second. No personal data.
~~~
