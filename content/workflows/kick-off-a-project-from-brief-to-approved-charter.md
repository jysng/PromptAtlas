---
title: "Kick Off a Project From Brief to Approved Charter"
description: "Takes a rough project brief through a sponsor-ready charter, a RACI matrix, a scored risk register and a kickoff meeting agenda with a ready-to-send invite."
category: "Productivity"
profession: "Project & Operations Manager"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["project-kickoff", "project-charter", "raci", "risk-management"]
variables: ["project_brief", "team_roles", "constraints", "kickoff_date"]
time_saved: "4–5 hours"
verified_date: "2026-12"
---
## Draft the charter
Turn the brief into a one-page charter. Check the Decisions needed list with your sponsor before moving on.
~~~prompt
You are a senior project manager who writes charters a sponsor can approve in one reading.

Project brief or kickoff notes: {{project_brief}}
Team roles available: {{team_roles}}
Constraints (deadline, budget, compliance, dependencies): {{constraints}}

Write a one-page charter with these sections:
1. **Purpose** (one line) and **business case** (2–3 sentences).
2. **Objectives**: 2–4 SMART objectives.
3. **Scope table**: Item | In / Out | Notes, with at least 3 out-of-scope items.
4. **Milestones**: Milestone | Deliverable | Target date | Owner role.
5. **Budget and resources** as known, with "(estimate)" where applicable.
6. **Success criteria**.
7. **Decisions needed**, each with decider and deadline.

Use only what the brief supports; write "[TBD]" for missing facts and mark assumptions "(assumption)". Under 600 words.
~~~

## Assign ownership with a RACI
Map every milestone deliverable to the team roles. Confirm any "?" assignments with the people involved.
~~~prompt
You are a project governance specialist. Using the charter below and these team roles: {{team_roles}}, build a RACI matrix.

Charter from the previous step:
{{previous_output}}

Output:
1. **RACI matrix**: deliverables from the charter's milestones as rows, roles as columns; exactly one A per row; mark uncertain assignments with "?".
2. **Health check**: rows with no R, roles overloaded with R's, too many C's, roles not used.
3. **Decision rights**: who has final say on scope, budget, schedule and quality.

Then repeat the charter's milestones and objectives in under 100 words so the next step has the context.
~~~

## Build the risk register
Identify and score the risks the plan faces. Review the top three with your sponsor.
~~~prompt
You are a delivery manager who runs practical risk workshops. Using the charter summary and RACI below, plus these constraints: {{constraints}}, build a risk register.

Charter summary and RACI from the previous step:
{{previous_output}}

Output:
1. **Risk register**: 8–12 risks in a table with columns: ID | Risk ("If ___ then ___") | Likelihood 1–5 | Impact 1–5 | Score | Response | Mitigation | Trigger | Owner role (from the RACI). Sort by score.
2. **Top 3 risks** with the first action for each this week.
3. **Assumptions to validate** before kickoff.

Mitigations must be concrete actions, not "monitor". Mark inferred risks "(inferred)".
~~~

## Plan the kickoff meeting
Create an agenda and invite for the kickoff on the chosen date. Attach the charter, RACI and risk register to the invite.
~~~prompt
You are a project manager preparing a kickoff meeting on {{kickoff_date}}. Using the risk register and earlier context below, plan the meeting.

Risk register from the previous step:
{{previous_output}}

Output:
1. **Agenda** (60–90 minutes): a table with columns: Time | Item | Purpose (Inform / Discuss / Decide) | Lead role. Include objectives and scope, roles and RACI, top risks, ways of working (cadence, tools, status reporting), decisions needed and next steps.
2. **Decisions to secure in the meeting**: numbered list.
3. **Invite email**: under 150 words, with purpose, pre-reading and what attendees should bring.
4. **Action log template**: a table with columns: Action | Owner | Due | Status, pre-filled with any actions already known.
~~~
