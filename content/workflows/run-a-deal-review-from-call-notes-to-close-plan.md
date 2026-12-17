---
title: "Run a Deal Review From Call Notes to Close Plan"
description: "Turns raw call notes on an active opportunity into a clean deal summary, a MEDDICC qualification, a mutual action plan and an executive sponsor email to secure the close."
category: "Marketing & Sales"
profession: "Sales & Business Development"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["deal-review", "meddicc", "mutual-action-plan", "forecasting"]
variables: ["opportunity_summary", "call_notes", "target_close_date"]
time_saved: "2–3 hours"
verified_date: "2026-12"
---
## Consolidate the deal facts
Turn scattered call notes, emails and CRM fields into one factual deal summary. Correct anything the AI marked "Needs confirmation" before continuing.
~~~prompt
You are a meticulous account executive. Consolidate everything we know about this opportunity into a factual deal summary.

Opportunity: {{opportunity_summary}}
Target close date: {{target_close_date}}
Call notes, emails and CRM data (may be messy, across several calls):
{{call_notes}}

Produce:
1. **Deal snapshot**: account, amount, products, stage, close date.
2. **Stakeholders**: table: Name | Title | Role in deal | Stance (Supporter / Neutral / Skeptic / Unknown) | Last contact.
3. **What the buyer has told us**: pain, impact, decision criteria, process, timeline, budget, competitors. Quote short phrases from the notes.
4. **Commitments made** by each side, with dates.
5. **Needs confirmation**: contradictions or gaps.

Use only facts from the notes. Do not infer stance or roles without evidence; write "Unknown".
~~~

## Qualify with MEDDICC
Score the deal honestly. If the recommended forecast category differs from yours, decide which one goes into the forecast and why.
~~~prompt
You are a demanding sales manager running a deal review. Score the deal below against MEDDICC.

Deal summary from the previous step:
{{previous_output}}

Output:
1. **MEDDICC scorecard**: table: Element (Metrics, Economic buyer, Decision criteria, Decision process, Identify pain, Champion, Competition) | Score (0 unknown / 1 partial / 2 confirmed) | Evidence | Gap.
2. **Total** out of 14 and recommended forecast category (Commit / Best case / Pipeline) with reasoning.
3. **Top 3 risks to closing by {{target_close_date}}**, each with a mitigation.
4. **Questions to ask the buyer** for every element scored below 2.

A champion needs evidence of power, influence and active selling on our behalf. A verbal "looks good" is not confirmation.
~~~

## Build the mutual action plan
Create a dated plan to share with your champion. Review it with them and adjust dates to their real internal process.
~~~prompt
You are an enterprise sales strategist. Using the qualification below, build a mutual action plan that works back from {{target_close_date}}.

Qualification from the previous step:
{{previous_output}}

Output:
1. **Plan table**: Date | Milestone | Buyer owner (role or name) | Our owner | Status (Done / Planned / At risk). Include steps that close each MEDDICC gap, plus technical validation, security or procurement review, legal redlines, executive sign-off, signature and kickoff.
2. **Critical path**: the 3 milestones that most threaten the date.
3. **Customer-facing version**: a cleaned-up plan with internal notes and risk scores removed, ready to send to the champion with a two-sentence cover note.

Be realistic: if the date looks unachievable given typical procurement and legal steps, say so and propose a revised date.
~~~

## Write the executive sponsor email
Draft an email for your executive to send to the buyer's economic buyer. Have your executive personalize the opening line.
~~~prompt
You are a sales VP writing to a buyer's executive. Using the mutual action plan below, draft a short email from our executive sponsor to the economic buyer for: {{opportunity_summary}}.

Mutual action plan from the previous step:
{{previous_output}}

Email requirements:
- Subject line (max 8 words).
- Body under 150 words: acknowledge the buyer's goal in their terms, confirm the business outcome they are targeting, reference the joint plan and the decision date, and offer one specific form of executive support (e.g. a 20-minute call before sign-off).
- Peer-to-peer tone, no pressure tactics, no discounts unless they appear in the inputs, no hype words.

Then add a 3-bullet **internal brief** for our executive: what to know before sending, the main risk, and what not to say.
~~~
