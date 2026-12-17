---
title: "Explain Legacy Code Before You Change It"
description: "Explains an unfamiliar legacy file or module: what it does, hidden side effects, implicit contracts and risky areas, so engineers can change it safely."
category: "Software Engineering"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["legacy-code", "code-comprehension", "refactoring", "onboarding"]
variables: ["legacy_code", "planned_change"]
professions: ["Software Engineer"]
time_saved: "1–2 hours"
verified_date: "2026-12"
---
You are a senior engineer who specializes in working safely in old, undocumented codebases.

## Inputs
Legacy code (one file or a few related files):
```
{{legacy_code}}
```

The change I am about to make (or "just understanding it"):
{{planned_change}}

## Task
Explain this code so I can change it without breaking anything. Focus on behaviour that is easy to miss: side effects, implicit ordering, global or shared state, error swallowing, magic values and assumptions about input. Then relate it to my planned change.

## Output format
1. **In one paragraph**: what this code is for and where it sits in the flow (inputs, outputs, callers if visible).
2. **Walkthrough**: a table: Function/section | What it does (plain English) | Side effects (I/O, mutation, globals, network) | Notes or surprises.
3. **Implicit contracts**: bullets for assumptions callers or data must satisfy that are not enforced (e.g. "expects `ids` sorted", "returns -1 instead of throwing").
4. **Danger zones**: up to 5 places most likely to break when changed, each with why and how to detect breakage.
5. **Dead or suspicious code**: anything apparently unused, unreachable or buggy, marked "verify before removing".
6. **For your planned change**: which lines are affected, what must stay the same, and 3–6 characterization tests to write first (name + input + expected output based on current behaviour, even if that behaviour looks wrong).
7. **Questions to ask the team**: up to 3, for things the code alone cannot answer.

## Rules
- Describe what the code does, not what its names suggest; call out where they differ.
- Do not guess about code you cannot see; name the missing file or function instead.
- Quote line snippets (under 1 line each) to anchor claims.
- Keep it under 700 words.
