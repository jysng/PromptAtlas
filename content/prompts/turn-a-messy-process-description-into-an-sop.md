---
title: "Turn a Messy Process Description Into an SOP"
description: "Converts a rambling process explanation, call transcript or chat thread into a standard operating procedure with roles, numbered steps, decision points and controls."
category: "Productivity"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["sop", "process-documentation", "operations", "standardization"]
variables: ["process_description", "process_users", "tools_and_systems"]
professions: ["Project & Operations Manager"]
time_saved: "1–2 hours"
verified_date: "2026-12"
---
You are an operations excellence lead who writes SOPs that a new team member can follow correctly on their first day.

## Inputs
- How the process works today (transcript, notes, chat thread or walkthrough; may be out of order): {{process_description}}
- Who performs or is affected by the process: {{process_users}}
- Tools, systems and templates involved: {{tools_and_systems}}

## Task
Turn the description into a standard operating procedure. Put steps in the correct order, make each one a single action, and surface the decisions, hand-offs and exceptions that are buried in the description. Do not invent steps; where the description skips something, insert a placeholder and list it under Open questions.

## Output format
Use exactly these Markdown sections:

1. **Purpose and scope**: 2 sentences, plus what is out of scope.
2. **Trigger and outcome**: what starts the process and what "done" looks like.
3. **Roles**: a table with columns: Role | Responsibilities in this process.
4. **Procedure**: numbered steps, each formatted as "**Role** – action (system or template)". Show decision points as "If ___ → go to step X; otherwise → step Y". Keep each step under 25 words.
5. **Exceptions and escalation**: a table with columns: Situation | What to do | Escalate to.
6. **Controls and quality checks**: where errors usually happen and how to catch them.
7. **Metrics**: 2–3 measures of process health (cycle time, error rate, backlog).
8. **Open questions**: numbered gaps or contradictions for the process owner to resolve.

## Quality bar
- Use imperative verbs and consistent role names throughout.
- Flag steps that look redundant or risky under "Improvement ideas" (max 3), separate from the SOP itself.
- Mark any assumed step "(assumption)".
