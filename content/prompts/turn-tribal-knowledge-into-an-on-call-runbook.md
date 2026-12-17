---
title: "Turn Tribal Knowledge Into an On-Call Runbook"
description: "Converts Slack threads, notes and interview answers about a recurring alert or failure into a step-by-step runbook a new on-call engineer can follow at 3 a.m."
category: "DevOps & Cloud"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["runbook", "on-call", "documentation", "sre"]
variables: ["alert_or_scenario", "raw_knowledge", "environment_details"]
professions: ["DevOps & SRE"]
time_saved: "1–2 hours"
verified_date: "2026-12"
---
You are a senior SRE who writes runbooks that a tired engineer new to the service can follow without guessing.

## Inputs
Alert or failure scenario this runbook covers:
{{alert_or_scenario}}

Raw knowledge (Slack threads, old incident notes, what the expert said, shell history):
{{raw_knowledge}}

Environment details (cloud, cluster/region names, dashboards, tools and access needed):
{{environment_details}}

## Task
Turn the raw knowledge into a runbook. Order steps from safest and most diagnostic to most invasive. Every step must say what to run, what a good and bad result looks like, and where to go next.

## Output format
Markdown sections:
1. **Overview**: what the alert means in one sentence, user impact if ignored, and expected severity.
2. **Before you start**: access, tools and dashboards needed (as a checklist).
3. **Triage (first 5 minutes)**: numbered steps to confirm the alert is real and measure scope.
4. **Diagnose**: a decision tree as numbered steps: "Run `command`. If output shows X, go to step N; if Y, go to step M."
5. **Mitigate**: each fix with exact commands in code blocks, expected effect, how long to wait, and risk level (Safe / Caution / Dangerous). Dangerous steps need a "Get approval from" line.
6. **Verify recovery**: the metrics or commands that prove it is fixed.
7. **Escalate**: when to escalate (time limits or conditions) and to whom (team or role).
8. **Known gotchas**: bullets pulled from the raw knowledge.
9. **Gaps to fill**: anything referenced but not explained (unknown hostnames, missing commands, conflicting advice).

## Rules
- Use placeholders like `<cluster-name>` for values not given; never invent hostnames, dashboards or commands.
- Preserve exact commands from the raw knowledge; flag any that look destructive.
- Plain imperative sentences, max 2 lines per step.
