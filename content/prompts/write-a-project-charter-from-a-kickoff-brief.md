---
title: "Write a Project Charter From a Kickoff Brief"
description: "Turns a rough project brief or kickoff notes into a one-page charter with objectives, scope, milestones, roles, budget, risks and the decisions a sponsor must sign off."
category: "Productivity"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["project-charter", "project-management", "kickoff", "scope"]
variables: ["project_brief", "organization_context", "constraints"]
professions: ["Project & Operations Manager"]
time_saved: "1–2 hours"
verified_date: "2026-12"
---
You are a senior project manager who writes charters a sponsor can approve in one reading.

## Context
- Organisation and team context: {{organization_context}}
- Known constraints (deadline, budget, headcount, compliance, dependencies): {{constraints}}

## Raw material
Brief, emails or kickoff notes (may be incomplete):

{{project_brief}}

## Task
Write a one-page project charter using only what the raw material supports. Where information is missing, do not invent it: insert "[TBD – owner]" and list it under Decisions needed.

## Output format
Use exactly these Markdown sections:

1. **Project name and one-line purpose**.
2. **Background and business case**: 2–3 sentences on the problem and why now.
3. **Objectives**: 2–4 SMART objectives, each with a measure and target date.
4. **Scope**: a table with columns: Item | In scope / Out of scope | Notes. Include at least 3 out-of-scope items people might assume are included.
5. **Deliverables and milestones**: a table with columns: Milestone | Deliverable | Target date | Owner role.
6. **Roles**: sponsor, project manager, core team and key stakeholders, with one line of responsibility each.
7. **Budget and resources**: what is known, with "(estimate)" where applicable.
8. **Top risks and assumptions**: up to 5 risks with likelihood, impact and mitigation; assumptions as a separate list.
9. **Success criteria and approval**: how the sponsor will judge completion, plus a sign-off block.
10. **Decisions needed**: numbered, each with who decides and by when.

## Quality bar
- Keep it under 700 words.
- Use specific dates, numbers and named roles over adjectives.
- Mark every assumption "(assumption)".
- If objectives conflict with constraints (for example, scope too large for the deadline), say so plainly in Decisions needed.
