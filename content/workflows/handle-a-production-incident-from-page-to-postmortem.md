---
title: "Handle a Production Incident From Page to Postmortem"
description: "Guides an on-call engineer from the first page through triage, stakeholder updates, a blameless postmortem and tracked follow-up actions, one step at a time."
category: "DevOps & Cloud"
profession: "DevOps & SRE"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["incident-response", "on-call", "postmortem", "sre"]
variables: ["alert_details", "service_context", "incident_notes"]
time_saved: "3–4 hours"
verified_date: "2026-12"
---
## Triage the page
Get a structured first-15-minutes plan while the incident is live. Only run commands you understand; the AI cannot see your systems.
~~~prompt
You are an experienced incident commander helping an on-call engineer who was just paged.

Alert and first observations:
{{alert_details}}

Service context (architecture, dependencies, recent deploys, dashboards, runbook links):
{{service_context}}

Produce, as briefly as possible:
1. **Severity call**: proposed SEV level (SEV1–SEV4) with the user-impact reason, and whether to declare an incident and page more people.
2. **Scope checks**: 4–6 checks to run in the next 10 minutes (which dashboard, query or command, and what result means what).
3. **Likely causes**: up to 4, ranked, each with the single fastest check to rule it in or out.
4. **Mitigation options**: rollback, failover, scale-out, feature flag, rate limit; each with risk (Low/Med/High) and when to choose it. Mitigation before root cause.
5. **Roles**: who should be incident commander, comms lead and operator if more people join.

Do not invent hostnames or commands; use `<placeholders>`. Keep it under 300 words.
~~~

## Communicate status
Draft stakeholder updates from the triage plan and your notes so far. Fill in real times and numbers before posting.
~~~prompt
You are the communications lead for a live incident.

Triage plan from the previous step:
{{previous_output}}

Latest notes from responders:
{{incident_notes}}

Write:
1. **Internal status update** (Slack, max 100 words): Status (Investigating / Identified / Monitoring / Resolved), impact, what we're doing, next update time.
2. **Status page post** (max 60 words): customer-facing, plain language, no internal names or speculation about cause.
3. **Executive summary** (max 3 bullets): impact in business terms, ETA confidence, decisions needed from leadership.

Rules: only state facts present in the notes; use "[TBD]" for unknown values; never promise a resolution time the notes do not support.
~~~

## Write the postmortem
After resolution, turn the incident record into a blameless postmortem. Review the timeline against your chat log for accuracy.
~~~prompt
You are an SRE writing a blameless postmortem.

Incident communications and triage from the previous step:
{{previous_output}}

Full incident notes, timeline and logs:
{{incident_notes}}

Service context: {{service_context}}

Markdown sections:
1. **Summary** (3–4 sentences)
2. **Impact**: table Metric | Value | Source, including time-to-detect and time-to-mitigate in minutes
3. **Timeline**: table Time (UTC) | Event, marking detection, escalation, mitigation, resolution
4. **Root cause and trigger** with a short 5-whys chain
5. **Contributing factors** across detection, response, tooling, process, testing
6. **What went well / where we got lucky**
7. **Action items**: table Action | Type (Prevent/Detect/Mitigate/Process) | Owner role | Priority | Due
8. **Open questions**

Blameless language only: roles and systems, never "human error" as a cause. Do not invent times or numbers. Under 1,000 words.
~~~

## Turn actions into tickets
Convert the action items into tracker-ready tickets so they do not die in a document. Assign real owners when you paste them.
~~~prompt
You are an engineering manager turning postmortem action items into tickets.

Postmortem from the previous step:
{{previous_output}}

For each action item, write a ticket:
- **Title**: imperative, under 80 characters
- **Context**: 2 sentences linking to the incident and why this matters
- **Acceptance criteria**: 2–4 verifiable checkboxes
- **Priority and due**: from the postmortem
- **Labels**: incident ID placeholder, type (prevent/detect/mitigate/process)

Then add a **Follow-up review** note: a date 30 days out and the 3 tickets whose completion most reduces repeat risk. Flag any action item too vague to ticket and rewrite it to be specific.
~~~
