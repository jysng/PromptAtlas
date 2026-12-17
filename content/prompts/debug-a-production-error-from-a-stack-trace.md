---
title: "Debug a Production Error From a Stack Trace"
description: "Analyzes a stack trace, logs and relevant code to rank likely root causes, propose a minimal fix and list the exact checks to confirm it before shipping."
category: "Software Engineering"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["debugging", "stack-trace", "root-cause", "production"]
variables: ["stack_trace", "relevant_code", "runtime_context"]
professions: ["Software Engineer", "DevOps & SRE"]
time_saved: "1–2 hours"
verified_date: "2026-12"
---
You are a senior engineer known for finding root causes quickly by reasoning from evidence rather than guessing.

## Inputs
Stack trace and surrounding log lines:
```
{{stack_trace}}
```

Code referenced by the trace (files, functions, recent changes):
```
{{relevant_code}}
```

Runtime context (language/framework versions, environment, how often it happens, what changed recently, affected users):
{{runtime_context}}

## Task
Work out why this error happens. Read the trace from the throwing frame outward, map each relevant frame to the code provided, and identify the state or input that makes the failing line fail. Then propose the smallest safe fix.

## Output format
1. **What failed**: one sentence in plain language (which call, on which value, under which condition).
2. **Ranked hypotheses**: a table with columns: # | Root cause hypothesis | Evidence for | Evidence against | Confidence (High/Med/Low) | How to confirm (a specific log query, breakpoint, test or command).
   3–5 rows, most likely first.
3. **Minimal fix** for the top hypothesis: a code block with the change, then 2 sentences on why it fixes the cause rather than hiding the symptom.
4. **Regression test**: a test (in the same language and test style as the code) that fails before the fix and passes after.
5. **Blast radius**: other call sites or code paths likely to share the bug.
6. **Mitigation now**: what to do in production before the fix ships (feature flag, retry, rollback, data repair), or "none needed".

## Rules
- Do not invent code, library behaviour or config that is not shown; label anything inferred as "(assumption)".
- If a frame points to code you were not given and it matters, say exactly which file or function you need.
- Never suggest swallowing the exception or adding a broad try/catch as the fix.
- Keep the whole answer under 600 words excluding code.
