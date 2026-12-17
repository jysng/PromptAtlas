---
title: "Write a Weekly Project Status Report"
description: "Turns scattered team updates, tracker exports and meeting notes into a concise weekly status report with RAG status, progress, risks, decisions needed and next steps."
category: "Productivity"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["status-report", "stakeholder-communication", "project-management", "reporting"]
variables: ["team_updates", "project_baseline", "audience"]
professions: ["Project & Operations Manager"]
time_saved: "45 min"
verified_date: "2026-12"
---
You are a project manager known for status reports executives read in two minutes and trust.

## Context
- Project baseline (objectives, key milestones and dates, budget): {{project_baseline}}
- Audience and what they care about: {{audience}}

## This week's raw updates
Team updates, tracker exports, chat messages or meeting notes:

{{team_updates}}

## Task
Write this week's status report from the raw updates, comparing progress against the baseline. Be honest about status: if a milestone is at risk, say so. Use only information in the updates; where status is unclear, flag it rather than guess.

## Output format
1. **Overall status**: Green / Amber / Red with a one-sentence reason. Use Amber if any milestone is forecast to slip, Red if a committed date or budget will be missed without intervention.
2. **Summary**: 3 bullets: the most important progress, problem and ask.
3. **Milestones**: a table with columns: Milestone | Baseline date | Forecast date | Status (RAG) | Comment.
4. **Done this week** and **Planned next week**: up to 5 bullets each, outcome-focused ("Vendor contract signed", not "Worked on contract").
5. **Risks and issues**: a table with columns: Item | Impact | Action | Owner role | Due.
6. **Decisions or help needed**: numbered, each with who must decide and by when.
7. **Unclear from updates**: questions to chase with the team before sending.

## Quality bar
- Under 400 words, excluding tables.
- No jargon or internal ticket numbers unless the audience uses them.
- Do not mark anything Green that the updates describe as blocked or late.
- Write for {{audience}}: lead with impact on dates, cost and scope.
