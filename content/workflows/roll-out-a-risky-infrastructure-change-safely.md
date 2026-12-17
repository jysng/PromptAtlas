---
title: "Roll Out a Risky Infrastructure Change Safely"
description: "Plans a high-risk infrastructure change end to end: risk assessment, step-by-step change plan with rollback, a change request for approval and a post-change report."
category: "DevOps & Cloud"
profession: "DevOps & SRE"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["change-management", "infrastructure", "rollback", "deployment"]
variables: ["change_description", "environment_context", "change_window"]
time_saved: "2–3 hours"
verified_date: "2026-12"
---
## Assess the risk
Identify what can break and who would notice before writing a plan. Check the dependency list against your service map.
~~~prompt
You are a senior SRE assessing a planned infrastructure change.

Change: {{change_description}}
Environment (prod/staging, regions, dependencies, traffic, current health): {{environment_context}}

Produce:
1. **What changes**: plain-language summary in 2 sentences.
2. **Blast radius**: table Dependent system or user group | Effect if the change goes wrong | Detection signal.
3. **Failure modes**: 4–8 ways this could fail, each with likelihood (Low/Med/High), impact, and an early warning signal.
4. **Irreversible elements**: anything that cannot be rolled back (data migration, DNS TTLs, deleted resources), in bold.
5. **Risk rating**: Low / Medium / High with a one-paragraph justification.
6. **Missing information** that would change the rating.

Do not invent resources or dependencies; ask about them instead.
~~~

## Write the change plan
Get a step-by-step runbook with checkpoints and rollback for every step. Dry-run it in staging if at all possible.
~~~prompt
You are a senior SRE writing an executable change plan for the window: {{change_window}}

Risk assessment from the previous step:
{{previous_output}}

Change: {{change_description}}

Produce:
1. **Pre-checks**: checklist (backups verified, alerts silenced only where needed, on-call aware, rollback tested).
2. **Execution steps**: table # | Action (exact command or console action, with `<placeholders>`) | Expected result | Checkpoint metric and threshold | Rollback for this step | Time estimate.
   Use progressive rollout (one canary host/region/percentage first) wherever possible.
3. **Abort criteria**: specific metric thresholds or symptoms that mean stop and roll back immediately.
4. **Full rollback procedure**: numbered steps and expected duration.
5. **Post-change verification**: checks at +15 minutes, +1 hour and +24 hours.

Total plan must fit within {{change_window}} including rollback time; say so if it does not.
~~~

## Draft the change request
Produce the approval request for your CAB or change tool. Attach the full plan as a link.
~~~prompt
You are submitting a change request for approval.

Change plan from the previous step:
{{previous_output}}

Write a change request with these fields:
- **Title** (under 80 characters)
- **Summary** (2–3 sentences, business reason first)
- **Risk level and justification**
- **Impact during change** (expected user-visible effect, if any)
- **Window**: {{change_window}}
- **Implementation summary** (5 bullets max)
- **Rollback summary and time to roll back**
- **Testing done** (use "[fill in]" placeholders where evidence is needed)
- **Communication plan** (who is notified, when, through which channel)

Plus a 40-word announcement for the engineering channel. Under 350 words total.
~~~

## Report the outcome
After the change, summarize what happened for the record. Paste in your actual observations first.
~~~prompt
You are writing a post-change report. Below is the approved change request, followed by my notes on what actually happened during execution.

{{previous_output}}

Write:
1. **Outcome**: Successful / Successful with issues / Rolled back / Failed, in one line.
2. **What happened vs. plan**: table Step | Planned | Actual | Deviation.
3. **Impact observed**: user-visible effects with times and metrics, or "none observed".
4. **Follow-ups**: action items with owner role and due date.
5. **Lessons for next time**: 2–3 bullets.

Only use facts from my notes; mark anything I did not report as "[not recorded]". Under 300 words.
~~~
