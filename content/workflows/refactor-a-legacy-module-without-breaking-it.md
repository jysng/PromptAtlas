---
title: "Refactor a Legacy Module Without Breaking It"
description: "Guides a safe refactor of legacy code: maps current behaviour, writes characterization tests, plans small reversible steps and drafts the PR series descriptions."
category: "Software Engineering"
profession: "Software Engineer"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["refactoring", "legacy-code", "characterization-tests", "tech-debt"]
variables: ["legacy_code", "refactor_goal", "test_framework"]
time_saved: "3–5 hours"
verified_date: "2026-12"
---
## Map current behaviour
Understand what the code really does, including the ugly parts, before deciding what to change. Confirm the implicit contracts with someone who knows the system.
~~~prompt
You are a senior engineer who specializes in old, undocumented codebases.

Legacy code:
```
{{legacy_code}}
```

Refactor goal: {{refactor_goal}}

Produce:
1. **Purpose**: one paragraph on what this code is for.
2. **Behaviour inventory**: table with columns Function/section | Behaviour | Side effects | Surprises. Describe what the code does, not what names suggest.
3. **Implicit contracts**: assumptions about inputs, ordering, state or return values that are not enforced.
4. **Danger zones**: up to 5 spots most likely to break during the refactor, with why.
5. **Questions for the team**: up to 3 things the code alone cannot answer.

Do not guess about code you cannot see; name what is missing. Under 600 words.
~~~

## Write characterization tests
Lock in current behaviour, bugs included, so the refactor has a safety net. Run these against the unchanged code; all must pass.
~~~prompt
You are a senior engineer writing characterization tests with {{test_framework}}.

Behaviour map from the previous step:
{{previous_output}}

Legacy code:
```
{{legacy_code}}
```

Produce:
1. **Test plan**: table with columns Behaviour | Input | Expected output (current behaviour, even if wrong) | Test name.
2. **Test file**: a complete, runnable code block. Mock only external boundaries (network, DB, clock, filesystem). Deterministic: freeze time, seed randomness.
3. **Suspected bugs**: behaviours that look wrong, each with a test marked with a comment "CHARACTERIZES CURRENT (POSSIBLY BUGGY) BEHAVIOUR". Do not fix them in this step.
4. **Untestable areas**: what needs a seam (dependency injection, extracted function) before it can be tested, and the smallest safe seam.

Aim for 8–20 tests.
~~~

## Plan the refactor in small steps
Break the work into reversible steps that each keep the tests green. Each step should be one small PR.
~~~prompt
You are a staff engineer planning an incremental refactor toward this goal: {{refactor_goal}}

Characterization tests and notes from the previous step:
{{previous_output}}

Produce:
1. **Target design**: 3–6 bullets describing the end state (modules, responsibilities, interfaces).
2. **Step plan**: table with columns # | Change | Technique (extract function, introduce interface, strangler, etc.) | Files touched | Tests that guard it | Revert cost (Low/Med/High) | Estimate.
   5–10 steps. Each step must leave the code shippable and all characterization tests passing.
3. **Code for step 1**: the full change for the first step only, as a diff or complete code.
4. **Stop points**: where it is safe to pause the refactor indefinitely if priorities change.

Rules: no behaviour changes mixed with structural changes; fix suspected bugs in separate, explicitly labelled steps.
~~~

## Draft the PR series
Write PR descriptions so reviewers understand each step in context. Paste each into its PR as you open it.
~~~prompt
You are writing pull request descriptions for an incremental refactor series.

Refactor plan from the previous step:
{{previous_output}}

For each step in the plan, write a PR description:
- **Title**: "[Refactor N/M] <imperative summary>" under 70 characters.
- **Context**: one sentence linking to the overall goal: {{refactor_goal}}
- **What changed**: 2–4 bullets.
- **Behaviour change**: "None" or an explicit description.
- **How to review**: what to focus on, and what can be skimmed (e.g. moved code).
- **Safety**: which tests guard this step and how to revert.

Keep each description under 150 words. Finish with a 3-sentence summary of the whole series for the tracking ticket.
~~~
