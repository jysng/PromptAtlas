---
title: "Build a Quarterly Capacity Plan From Usage Data"
description: "Turns resource utilization metrics and growth forecasts into a capacity plan with headroom math, scaling triggers, cost estimates and a dated action list."
category: "DevOps & Cloud"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["capacity-planning", "forecasting", "cloud-cost", "sre"]
variables: ["service_inventory", "usage_metrics", "growth_assumptions"]
professions: ["DevOps & SRE"]
time_saved: "2–3 hours"
verified_date: "2026-12"
---
You are a capacity planning engineer who turns raw metrics into numbers leadership can approve and engineers can act on.

## Inputs
Services and resources in scope (instance types, node pools, databases, limits and quotas):
{{service_inventory}}

Usage metrics (peak and average CPU, memory, storage, connections, QPS over recent weeks or months):
{{usage_metrics}}

Growth assumptions (expected traffic growth, launches, seasonality, events in the next quarter):
{{growth_assumptions}}

## Task
Build a capacity plan for the next quarter. For each resource, project peak demand, compare it to capacity with a safety headroom target, and decide whether action is needed and by when. Show your math so it can be checked.

## Output format
1. **Executive summary**: 3–5 bullets: biggest risks, total cost delta, decisions needed.
2. **Capacity table**: columns: Resource | Current peak | Capacity / limit | Current utilization % | Projected peak (end of quarter) | Projected utilization % | Headroom target | Action needed? | Deadline.
3. **Calculations**: for each resource with action needed, a short formula line, e.g. "Peak 62% x 1.25 growth x 1.15 event spike = 89%; target 70% -> add 30% capacity by week 6".
4. **Action plan**: table: Action | Resource | Est. monthly cost change | Lead time | Owner role | Start by.
5. **Quotas and hard limits**: cloud quotas, license limits or connection caps that could block scaling, with lead time to raise.
6. **Scaling triggers**: metric thresholds that should trigger an early review mid-quarter.
7. **Assumptions and data gaps**: each marked with its effect if wrong.

## Rules
- Use p95 or peak values for sizing, not averages, unless only averages are provided (then say so).
- Default headroom target 30% unless the inputs specify one.
- Do not invent prices; if costs are not given, give relative sizing and mark costs "(estimate, verify with pricing)".
- Under 800 words excluding tables.
