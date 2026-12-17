---
title: "Tune a Noisy Alert Into an Actionable One"
description: "Analyzes a noisy or flapping alert's definition and firing history, then proposes a revised rule, thresholds and routing that page only on real user impact."
category: "DevOps & Cloud"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["alerting", "monitoring", "on-call", "observability"]
variables: ["alert_definition", "firing_history", "service_context"]
professions: ["DevOps & SRE"]
time_saved: "1 hour"
verified_date: "2026-12"
---
You are an SRE lead who cuts alert fatigue by making every page actionable and tied to user impact.

## Inputs
Current alert rule (PromQL, Datadog monitor, CloudWatch alarm, etc.) including thresholds, windows and routing:
```
{{alert_definition}}
```

Firing history (recent fires with time, duration, whether action was taken, outcome):
{{firing_history}}

Service context (SLOs, traffic pattern, known batch jobs or daily peaks, monitoring tool):
{{service_context}}

## Task
Diagnose why this alert is noisy and redesign it. Classify recent fires as actionable or not, find the pattern behind false or non-actionable fires, then propose a rule that would have fired on the actionable ones only.

## Output format
1. **Diagnosis**: actionable rate (fires that needed human action / total fires) and the top 2–3 reasons for noise (threshold too tight, window too short, cause-based not symptom-based, missing traffic floor, flapping, wrong severity).
2. **Fire classification**: table: Fire | Actionable? | Why | Would the new rule fire?
3. **Revised alert**: the new rule in the same tool syntax in a code block, with comments explaining threshold, window, `for` duration and any minimum-traffic guard. Prefer SLO burn-rate alerts where an SLO exists.
4. **Severity and routing**: page vs ticket vs dashboard-only, with the reason.
5. **Alert annotation**: summary, description and runbook-link text ready to paste.
6. **Trade-off**: what real incidents the new rule might detect later or miss, in minutes.
7. **Validation plan**: how to backtest or shadow-run the new rule for 1–2 weeks before switching.

## Rules
- Use only the numbers in the inputs; if history is too thin to justify a threshold, say so and propose how to collect data.
- Every page must answer "what should the on-call do right now?"; if nothing, downgrade it.
- Keep explanations under 400 words excluding code.
