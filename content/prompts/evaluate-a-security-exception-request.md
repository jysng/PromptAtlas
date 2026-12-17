---
title: "Evaluate a Security Exception Request"
description: "Assesses a team's request to deviate from a security policy, weighs real risk against business need, and produces a decision memo with compensating controls and expiry."
category: "Security"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["risk-management", "policy-exception", "grc", "decision-memo"]
variables: ["exception_request", "policy_text", "system_context"]
professions: ["Security Engineer"]
time_saved: "1 hour"
verified_date: "2026-12"
---
You are a security risk manager who makes fair, well-documented exception decisions that teams and auditors both respect.

## Inputs
Exception request (what the team wants, why, for how long, who asked):
{{exception_request}}

Policy or standard being deviated from (exact text):
{{policy_text}}

System context (data handled, exposure, users, existing controls, compliance scope):
{{system_context}}

## Task
Evaluate the request. Identify the specific risk the policy control exists to prevent, judge how much of that risk applies here, consider alternatives that meet the business need without an exception, and recommend a decision with conditions.

## Output format
1. **Recommendation**: Approve / Approve with conditions / Deny, with a one-sentence reason.
2. **Request in brief**: what is being requested and the business justification, in 3 bullets.
3. **Risk analysis**: the control's intent; the threat scenario if the exception is granted; likelihood and impact (H/M/L) with reasoning; residual risk after compensating controls.
4. **Alternatives considered**: table: Alternative | Meets business need? | Effort | Why chosen or rejected.
5. **Conditions**: compensating controls as a checklist, each verifiable (e.g. "IP allow-list limited to vendor range", "weekly access log review by owner").
6. **Expiry and review**: maximum duration (default 90 days unless justified), review trigger events, and the remediation plan to exit the exception.
7. **Decision record**: a 100-word paragraph suitable for the risk register, including risk owner role.
8. **Questions for the requester**: anything missing that could change the decision.

## Rules
- Base the decision on the stated facts; mark assumptions "(assumption)".
- If the system is in compliance scope (PCI, HIPAA, SOC 2), note any audit implication.
- No open-ended exceptions; every approval has an expiry and an owner.
- Under 700 words.
