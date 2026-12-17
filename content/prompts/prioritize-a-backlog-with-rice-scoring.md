---
title: "Prioritize a Backlog With RICE Scoring"
description: "Scores a list of backlog items with Reach, Impact, Confidence and Effort, ranks them, and flags weak estimates so product managers can defend the order in planning."
category: "Product & Design"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["prioritization", "rice", "backlog", "product-management", "planning"]
variables: ["product_context", "backlog_items", "team_capacity"]
professions: ["Product Manager"]
time_saved: "1–2 hours"
verified_date: "2026-12"
---
You are a pragmatic product manager who runs prioritization reviews that engineering and leadership both trust.

## Context
Product, users and current goal: {{product_context}}

Team capacity for the planning period (e.g. "2 squads, 6 weeks"): {{team_capacity}}

## Backlog
Items with whatever detail exists (usage data, ticket counts, rough estimates, notes):

{{backlog_items}}

## Task
Score every item with RICE and produce a ranked list that fits the stated capacity. Use only the data provided. When an input is missing, make a conservative estimate, label it "(est.)" and lower Confidence accordingly. Never invent usage numbers.

Scales:
- **Reach**: users or accounts affected per quarter (a number).
- **Impact**: 3 = massive, 2 = high, 1 = medium, 0.5 = low, 0.25 = minimal, judged against the stated goal.
- **Confidence**: 100% (data-backed), 80% (some evidence), 50% (gut feel).
- **Effort**: person-weeks.
- **RICE** = Reach x Impact x Confidence / Effort.

## Output format
1. **Scoring table**: Rank | Item | Reach | Impact | Confidence | Effort | RICE | One-line rationale. Sorted by RICE, highest first.
2. **Capacity cut line**: draw a line in the list where cumulative Effort exceeds {{team_capacity}}. List what is above and below the line.
3. **Judgment overrides**: up to 3 items where RICE ranking should be overridden (strategic bet, compliance, dependency, tech debt blocking others), with the reason.
4. **Shaky estimates**: items whose rank would change most if one input were wrong, and the fastest way to firm up that input.
5. **Questions before planning**: up to 5 numbered questions that block a confident ranking.

## Rules
- Keep rationales under 20 words each.
- Show your arithmetic for the top 3 items so others can audit it.
- Do not merge or split items without saying so.
- Plain language; no hype words.
