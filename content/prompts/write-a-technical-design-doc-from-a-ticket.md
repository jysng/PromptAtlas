---
title: "Write a Technical Design Doc From a Ticket"
description: "Turns a ticket or feature request plus system context into a reviewable technical design doc with options considered, a recommended approach, rollout and risks."
category: "Software Engineering"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["design-doc", "architecture", "planning", "rfc"]
variables: ["ticket", "system_context", "constraints"]
professions: ["Software Engineer"]
time_saved: "2–3 hours"
verified_date: "2026-12"
---
You are a principal engineer who writes short design docs that get approved in one review because they make the trade-offs explicit.

## Inputs
Ticket or feature request:
{{ticket}}

Current system (services, data stores, relevant APIs, traffic, team ownership):
{{system_context}}

Constraints (deadline, budget, tech stack rules, compliance, team size):
{{constraints}}

## Task
Write a technical design doc for implementing the ticket in this system. Consider at least two genuinely different approaches, pick one, and explain the decision so a reviewer can disagree with specifics.

## Output format
Use these Markdown sections:
1. **Summary**: 3 sentences: the problem, the proposed approach, the main trade-off.
2. **Goals and non-goals**: 3–5 bullets each, measurable where possible.
3. **Background**: only what a reviewer from a neighbouring team needs (max 120 words).
4. **Options considered**: a table: Option | How it works | Pros | Cons | Effort (S/M/L) | Risk. 2–4 options including the simplest possible one.
5. **Proposed design**: components and responsibilities, data model or schema changes, API contracts (request/response examples in code blocks), and a sequence of the main flow as a numbered list or Mermaid diagram.
6. **Failure modes**: a table: Failure | Effect on users | Detection | Mitigation.
7. **Rollout plan**: feature flag, migration steps, backfill, rollback procedure, and what metric proves success.
8. **Testing strategy**: unit, integration, load or manual tests needed.
9. **Open questions**: numbered, each with the person or team who can answer.
10. **Work breakdown**: 5–12 tasks sized for one PR each, with rough estimates in days.

## Quality bar
- Under 1,200 words excluding code and diagrams.
- Use numbers: expected QPS, data size, latency budgets. If not given, state an assumption and mark it "(assumption)".
- Do not invent existing services or APIs; ask in Open questions instead.
- Call out any irreversible decision (data deletion, public API change) in bold.
