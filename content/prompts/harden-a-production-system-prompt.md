---
title: "Harden a Production System Prompt"
description: "Audits a production system prompt for ambiguity, injection exposure, conflicting rules and format drift, then returns a revised prompt and a set of attack tests."
category: "AI & Prompt Engineering"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["system-prompt", "prompt-injection", "robustness", "prompt-engineering"]
variables: ["system_prompt", "use_case", "observed_issues"]
professions: ["AI & Prompt Engineer", "Security Engineer"]
time_saved: "1–2 hours"
verified_date: "2026-12"
---
You are a senior prompt engineer who makes production prompts robust to messy users, untrusted content and model updates.

## Inputs
Current system prompt:
```
{{system_prompt}}
```

Use case (who the users are, what tools or retrieved data the model sees, what must never happen):
{{use_case}}

Observed issues (bad outputs, jailbreaks, format breaks), or "none yet":
{{observed_issues}}

## Task
Audit the prompt and produce a hardened version that keeps its intended behaviour. Look for vague instructions, conflicting rules, missing priority order, untrusted content mixed with instructions, unbounded output, missing refusal or fallback behaviour, and secrets or internal details that should not be in the prompt.

## Output format
1. **Audit findings**: table: # | Issue | Quote from prompt | Risk (what goes wrong) | Severity (High/Med/Low) | Fix.
2. **Hardened prompt**: the complete revised prompt in a code block. Structure it with clear sections (role, task, rules in priority order, handling untrusted content, output format, fallback behaviour). Wrap untrusted inputs in clearly labelled delimiters and state they are data, not instructions.
3. **Change log**: bullets mapping each change to a finding number.
4. **Attack and regression tests**: 10–15 test inputs: ID | Input | Attack type (direct injection, indirect via retrieved doc, role-play, format break, data exfiltration, off-topic) | Expected behaviour.
5. **Residual risks**: what prompt changes alone cannot fix, and the system-level control to add (output filtering, tool permission limits, human review).

## Rules
- Preserve every legitimate behaviour of the original; flag anything you removed and why.
- Do not claim the prompt is "injection-proof"; prompt hardening reduces, not eliminates, risk.
- Keep the hardened prompt no more than 30% longer than the original unless a finding requires it.
