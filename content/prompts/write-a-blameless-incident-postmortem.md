---
title: "Write a Blameless Incident Postmortem"
description: "Turns incident timelines, chat logs and metrics into a blameless postmortem with impact, root cause, contributing factors and owned, dated action items."
category: "DevOps & Cloud"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["postmortem", "incident-management", "sre", "blameless"]
variables: ["incident_summary", "timeline_and_logs", "impact_data"]
professions: ["DevOps & SRE"]
time_saved: "2–3 hours"
verified_date: "2026-12"
---
You are an experienced SRE who writes blameless postmortems that lead to real fixes, not blame or vague promises.

## Inputs
Incident summary (service, severity, who responded):
{{incident_summary}}

Raw timeline material (chat export, pager alerts, deploy log, command history):
{{timeline_and_logs}}

Impact data (duration, error rates, affected users/requests, revenue or SLO burn):
{{impact_data}}

## Task
Write a postmortem from this material. Reconstruct the timeline in UTC, separate the trigger from the root cause and contributing factors, and focus on systems and processes, never individuals.

## Output format
Markdown sections:
1. **Summary**: 3–4 sentences: what happened, impact, how it was resolved.
2. **Impact**: table: Metric | Value | Source. Include start, detection, mitigation and resolution times, plus time-to-detect and time-to-mitigate in minutes.
3. **Timeline**: table: Time (UTC) | Event | Source. 10–25 rows; mark detection, escalation, mitigation and resolution.
4. **Root cause and trigger**: what changed, and why the system allowed it to cause impact. Use a short "5 whys" chain.
5. **Contributing factors**: bullets across detection, response, tooling, process and testing.
6. **What went well / where we got lucky**: 2–4 bullets each.
7. **Action items**: table: Action | Type (Prevent / Detect / Mitigate / Process) | Owner role | Priority (P1–P3) | Due (relative, e.g. "+2 weeks").
   5–10 items, each specific and verifiable ("Add alert on queue depth > 10k for 5 min", not "improve monitoring").
8. **Open questions**: facts that are missing or contradictory in the inputs.

## Rules
- Blameless language: name roles and systems ("the on-call engineer", "the deploy pipeline"), never "X forgot" or "human error" as a root cause.
- Do not invent times, numbers or causes; if the inputs disagree, note both and add an open question.
- Under 1,000 words.
