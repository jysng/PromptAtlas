---
title: "Ship a Prompt Change Behind an Eval Gate"
description: "Takes a production prompt change from failure analysis through a revised prompt, a regression eval plan and a release decision report, so changes ship on evidence."
category: "AI & Prompt Engineering"
profession: "AI & Prompt Engineer"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["prompt-engineering", "evals", "regression-testing", "release"]
variables: ["current_prompt", "failing_examples", "success_definition"]
time_saved: "3–4 hours"
verified_date: "2026-12"
---
## Analyze the failures
Find out why the current prompt fails before rewriting it. Check that the failure categories match what you see in the examples.
~~~prompt
You are an applied AI engineer doing error analysis.

Current production prompt:
```
{{current_prompt}}
```

Failing examples (input, output, and expected output or reviewer note):
{{failing_examples}}

What a successful output looks like:
{{success_definition}}

Produce:
1. **Per-example notes**: table Example ID | What went wrong | Failure category | Likely cause (prompt wording, missing instruction, missing example, conflicting rule, input ambiguity, model limitation).
2. **Failure taxonomy**: table Category | Count | % | Representative example.
3. **Prompt-fixable vs. not**: which categories a prompt change can plausibly fix, and which need retrieval, tools, validation or a model change.

Base every claim on the examples; note if the sample is under 20 examples.
~~~

## Revise the prompt
Write a targeted revision that addresses the prompt-fixable failures without breaking what works. Diff it against the original before testing.
~~~prompt
You are a senior prompt engineer revising a production prompt.

Error analysis from the previous step:
{{previous_output}}

Current prompt:
```
{{current_prompt}}
```

Produce:
1. **Revised prompt**: complete, in a code block. Make the smallest changes that address the prompt-fixable categories; keep structure and every legitimate behaviour.
2. **Change log**: table Change | Targets failure category | Risk of side effects.
3. **Predicted effect**: which failing examples should now pass, and which will not.

Rules: no length growth beyond 30% without justification; do not add few-shot examples copied verbatim from the failing set (that overfits the eval).
~~~

## Build the regression eval
Design the eval that decides whether the revision ships. Make sure it includes cases that currently pass, not just the failures.
~~~prompt
You are an evaluation engineer designing a release gate for a prompt change.

Revised prompt and change log from the previous step:
{{previous_output}}

Success definition: {{success_definition}}

Produce:
1. **Eval composition**: table Slice | Source | Count | Purpose. Include: the original failing examples (held-out variants, not only the exact ones), a sample of currently passing production cases to catch regressions, edge cases, and adversarial inputs.
2. **Scoring**: for each quality dimension, the method (deterministic check, regex, LLM judge with criteria, or human review) and the pass threshold.
3. **Release gate**: explicit rules, e.g. "ship if target-category pass rate improves by ≥ 20 points AND no slice regresses by more than 2 points AND zero critical safety failures".
4. **Run instructions**: number of samples per case if temperature > 0, and how to compare old vs. new prompt side by side.
~~~

## Make the release decision
Paste your eval results below the plan, then get a ship or no-ship recommendation with a changelog entry.
~~~prompt
You are the AI feature owner deciding whether to ship a prompt change. Below is the eval plan and release gate, followed by the results I measured for the old and new prompts.

{{previous_output}}

Produce:
1. **Decision**: Ship / Ship with monitoring / Do not ship, judged strictly against the release gate.
2. **Results table**: Slice | Old pass rate | New pass rate | Change | Gate met?
3. **Notable regressions**: specific cases that got worse and whether they matter.
4. **Rollout plan**: percentage rollout or A/B, metrics to watch for the first week, and rollback trigger.
5. **Changelog entry** (max 80 words) for the prompt version history: what changed, why, and measured effect.

Do not invent numbers: if results are missing, list exactly what must be measured.
~~~
