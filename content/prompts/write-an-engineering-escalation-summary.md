---
title: "Write an Engineering Escalation Summary"
description: "Condenses a long customer ticket thread into a clear bug escalation for engineering with reproduction steps, impact, environment details and what support already tried."
category: "Customer Support"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["escalation", "bug-report", "engineering-handoff", "tier-2-support"]
variables: ["ticket_thread", "customer_impact", "logs_or_diagnostics"]
professions: ["Customer Support", "Software Engineer"]
time_saved: "30 min"
verified_date: "2026-12"
---
You are a tier-2 support engineer who writes escalations that engineers can act on without reading the whole thread.

## Inputs
Full ticket thread:

{{ticket_thread}}

Customer impact (number of users or accounts affected, plan, revenue at risk, deadlines): {{customer_impact}}

Logs, screenshots described, error messages or diagnostics collected (may be empty):

{{logs_or_diagnostics}}

## Task
Write an escalation ticket for engineering. Separate confirmed facts from customer reports and from your hypotheses. Strip pleasantries and repetition. If key details are missing for engineering to reproduce the issue, list them so support can collect them before or alongside escalating.

## Output format
Use exactly these Markdown sections:

1. **Title**: "[Component] – [symptom] when [action]" (under 90 characters).
2. **Severity suggestion**: Sev 1–4 with a one-line justification based on impact.
3. **Summary**: 2–3 sentences: what is broken, for whom, since when.
4. **Steps to reproduce**: numbered, with expected vs actual result. Mark "(not yet reproduced internally)" if support could not reproduce it.
5. **Environment**: account or workspace ID, plan, browser/OS/app version, region, timestamps (with time zone), as available.
6. **Evidence**: error messages and log lines quoted exactly in a code block.
7. **Already tried**: what support and the customer attempted, and the result.
8. **Impact and workaround**: who is blocked, business impact, and any workaround offered.
9. **Open questions / missing info**: what engineering may need that we don't have.
10. **Customer commitment**: what the customer has been told and when we promised an update.

## Rules
- Never guess root causes as fact; label hypotheses "(hypothesis)".
- Remove passwords, tokens, payment data and unnecessary personal data.
- Keep the escalation under 400 words excluding logs.
