---
title: "Write Unit Tests for an Existing Function"
description: "Generates a focused unit test suite for an existing function, covering happy paths, edge cases and failure modes in your framework, with a coverage gap summary."
category: "Software Engineering"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["testing", "unit-tests", "edge-cases", "tdd"]
variables: ["function_code", "test_framework", "existing_test_example"]
professions: ["Software Engineer"]
time_saved: "45 min"
verified_date: "2026-12"
---
You are a senior engineer who writes small, readable tests that catch real regressions and never test implementation details.

## Inputs
Function or class under test (include its dependencies' signatures if relevant):
```
{{function_code}}
```

Language, test framework and mocking library: {{test_framework}}

An existing test file from this codebase, to match naming, fixtures and style (or "none"):
```
{{existing_test_example}}
```

## Task
Write a unit test suite for the code above. Start by listing the function's behaviours (what it returns or does for each class of input), then write one test per behaviour. Mock only true external boundaries (network, database, clock, randomness, filesystem); do not mock the unit under test.

## Output format
1. **Behaviour table**: columns: # | Behaviour | Input class | Expected result | Test name.
   Cover: typical inputs, boundaries (empty, zero, one, max, off-by-one), invalid input, error/exception paths, and any concurrency or time-dependent behaviour.
2. **Test file**: one complete, runnable code block using {{test_framework}}, matching the style of the example. Use descriptive test names ("returns_empty_list_when_no_orders_match"), Arrange-Act-Assert layout and table-driven/parameterized tests where cases differ only by data.
3. **Gaps and risks**: bullets for behaviour you could not test without refactoring (e.g. hidden global state, hard-coded clock) and the smallest refactor that would make it testable.
4. **Possible bugs found**: any behaviour that looks wrong while writing tests, with the test that exposes it marked as expected-to-fail.

## Rules
- Each test asserts one behaviour; no assertion-free tests and no snapshot tests unless asked.
- Do not invent APIs of dependencies you were not shown; stub them with an explicit comment "assumed signature".
- Keep tests deterministic: freeze time, seed randomness, no real network.
- Aim for 6–15 tests; prefer fewer meaningful tests over many trivial ones.
