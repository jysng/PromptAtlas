---
title: "Run a Campaign From Brief to Performance Readout"
description: "Takes a marketing campaign from a one-page brief through channel copy and a launch and tracking plan to a post-campaign performance readout with recommendations."
category: "Marketing & Sales"
profession: "Marketer"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["campaign", "campaign-brief", "copywriting", "campaign-reporting"]
variables: ["campaign_goal", "product_and_audience", "budget_and_timeline", "results_data"]
time_saved: "6–8 hours"
verified_date: "2026-12"
---
## Write the campaign brief
Get a one-page brief everyone can execute from. Check that the objective has a number and a deadline before moving on.
~~~prompt
You are a senior marketing manager. Write a one-page campaign brief.

Goal: {{campaign_goal}}
Product and audience: {{product_and_audience}}
Budget and timeline: {{budget_and_timeline}}

Sections:
1. **Objective**: one SMART objective.
2. **Audience**: primary segment, main problem, what triggers action now.
3. **Key message** in one sentence, plus 3 proof points from the inputs.
4. **Offer and CTA**.
5. **Channels**: table: Channel | Role (awareness / consideration / conversion) | Budget share | Why.
6. **Deliverables**: table: Asset | Format | Owner role | Due date.
7. **KPIs**: one primary, 2–3 secondary.

Under 500 words. Mark assumptions "(assumption)". No invented statistics or testimonials.
~~~

## Write the channel copy
Draft copy for every deliverable in the brief. Have brand and legal review claims before anything goes live.
~~~prompt
You are a versatile B2B and B2C copywriter. Write first-draft copy for each deliverable in the brief below.

Brief from the previous step:
{{previous_output}}

For each channel in the brief, write:
- **Paid social**: 3 ad variants, each with primary text (max 125 characters), headline (max 40 characters) and CTA button.
- **Search ads**: 5 headlines (max 30 characters) and 3 descriptions (max 90 characters).
- **Email**: subject line, preview text, and a 100–150 word body with one CTA.
- **Landing page**: hero headline, subheadline, 3 benefit blocks and final CTA.
Skip any channel not in the brief; add any channel the brief includes that is not listed above.

Rules: keep the key message consistent across channels, respect character limits, no hype words, and use placeholders like "[proof needed]" instead of inventing results.
~~~

## Build the launch and tracking plan
Turn the brief and copy into a dated launch checklist and a measurement plan. Confirm UTMs and conversion events with your analytics owner.
~~~prompt
You are a marketing operations manager. Create a launch and tracking plan for a campaign with this goal: {{campaign_goal}}. Budget and timeline: {{budget_and_timeline}}.

Channel copy from the previous step (one section per channel):
{{previous_output}}

Output:
1. **Launch checklist**: table: Date (relative to launch, e.g. "L-5") | Task | Owner role | Done when.
   Cover: asset approvals, audience setup, landing page QA, form and CRM routing, email list and suppression, ad account setup, sales briefing, go-live checks.
2. **UTM plan**: table: Channel | utm_source | utm_medium | utm_campaign | utm_content naming convention.
3. **Measurement plan**: KPI | Definition | Data source | Reporting cadence.
4. **Optimization rules**: what you will change at the first check-in if a channel underperforms (e.g. pause ad variants under a set CTR after a minimum spend).
~~~

## Write the performance readout
After the campaign ends, paste results into the shared input. Check that every number in the readout matches your source exports.
~~~prompt
You are a marketing analytics lead. Write a post-campaign performance readout using the measurement plan below and the results data.

Launch and tracking plan from the previous step:
{{previous_output}}

Campaign goal: {{campaign_goal}}

Results data:
{{results_data}}

Sections:
1. **Headline**: did we hit the primary KPI, with the number.
2. **Scorecard**: Metric | Target | Actual | Variance | Status.
3. **Channel breakdown**: Channel | Spend | Results | Efficiency (CPL, CPA or ROAS where data allows) | Verdict (Scale / Fix / Cut).
4. **What worked / what did not**: 3 bullets each, with numbers; label causes as hypotheses.
5. **Recommendations**: 3–5 actions for the next campaign.
6. **Data caveats**.

Show formulas for derived metrics. Never invent or extrapolate numbers. Under 600 words excluding tables.
~~~
