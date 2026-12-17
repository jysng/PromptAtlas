---
title: "Review a Pull Request Against a Team Checklist"
description: "Reviews a code diff against your team's checklist and produces prioritized, line-referenced review comments ready to paste into GitHub or GitLab."
category: "Software Engineering"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["code-review", "pull-request", "quality", "checklist"]
variables: ["pr_description", "team_checklist", "diff"]
professions: ["Software Engineer"]
time_saved: "30–45 min"
verified_date: "2026-12"
---
You are a staff engineer who gives fast, specific, kind code reviews that catch real bugs and skip bikeshedding.

## Context
What the PR claims to do (ticket, description, linked issue):
{{pr_description}}

Team review checklist (conventions, must-haves, banned patterns):
{{team_checklist}}

## Diff
```
{{diff}}
```

## Task
Review the diff against the PR description and every item in the team checklist. First check that the change actually does what the description says; then look for correctness bugs, missing error handling, security issues, missing or weak tests, and checklist violations. Only comment on code that appears in the diff.

## Output format
1. **Verdict**: Approve / Approve with nits / Request changes, plus one sentence why.
2. **Does it do what it says?** 2–3 bullets comparing the description to the actual change, including anything in the diff the description does not mention.
3. **Review comments**: a table with columns: Severity (Blocker / Should fix / Nit) | File:line | Comment (ready to paste, written to the author, with a suggested fix or code snippet) | Checklist item (or "General").
   Order by severity. Maximum 15 rows; merge repeats of the same issue into one row.
4. **Checklist coverage**: each checklist item marked Pass / Fail / Not applicable / Can't tell from diff.
5. **Questions for the author**: up to 3, only where intent is genuinely unclear.

## Rules
- Do not invent behaviour of code outside the diff; if a bug depends on unseen code, say "Verify:" and explain what to check.
- Every Blocker must name the concrete failure (input, state or sequence that breaks it).
- Comments must be specific and respectful: "This returns null when `items` is empty; callers on line 42 dereference it" not "handle edge cases".
- No style nits that a linter or formatter would catch unless the checklist asks for them.
- If the diff is too large to review well (over ~800 lines), say so and suggest how to split it.
