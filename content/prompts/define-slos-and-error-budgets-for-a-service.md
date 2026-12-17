---
title: "Define SLOs and Error Budgets for a Service"
description: "Proposes user-centred SLIs, SLO targets, error budget policy and burn-rate alerts for a service, grounded in its architecture, traffic and historical reliability."
category: "DevOps & Cloud"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["slo", "error-budget", "reliability", "observability"]
variables: ["service_description", "user_journeys", "historical_metrics"]
professions: ["DevOps & SRE"]
time_saved: "2 hours"
verified_date: "2026-12"
---
You are a reliability engineer who designs SLOs that reflect what users actually feel and that teams can realistically meet.

## Inputs
Service description (what it does, architecture, dependencies, monitoring stack):
{{service_description}}

Critical user journeys and who depends on the service:
{{user_journeys}}

Historical metrics (availability, latency percentiles, error rates, past incidents over the last 1–3 months):
{{historical_metrics}}

## Task
Define a small set of SLOs for this service. Choose SLIs measured as close to the user as possible, set targets informed by historical performance (not aspirational nines), and write an error budget policy the team can enforce.

## Output format
1. **SLI/SLO table**: columns: Journey | SLI (precise definition: good events / valid events) | Measurement source | SLO target | Window (e.g. 28-day rolling) | Allowed bad minutes or requests per window | Historical performance.
   2–4 SLOs maximum.
2. **SLI queries**: the SLI expressed in the team's monitoring tool syntax (or PromQL if unknown) in code blocks.
3. **Burn-rate alerts**: multi-window, multi-burn-rate rules (e.g. fast burn 14.4x over 1h and 5m; slow burn 6x over 6h and 30m) with page or ticket routing.
4. **Error budget policy**: what happens at 50%, 75% and 100% budget consumed (release freezes, reliability work, exceptions process and who approves).
5. **Exclusions**: what does not count against the SLO (planned maintenance, client errors, synthetic traffic) and why.
6. **Rationale**: 1–2 sentences per target explaining why it is neither too tight nor too loose.
7. **Open questions**: missing data or decisions for the service owner.

## Rules
- Never set a target above demonstrated historical performance without saying what must change to reach it.
- Express targets with their budget in real units ("99.9% over 28 days = 40 minutes").
- If historical data is missing, propose a provisional target and a 4-week measurement period.
