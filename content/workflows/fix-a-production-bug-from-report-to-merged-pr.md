---
title: "Fix a Production Bug From Report to Merged PR"
description: "Takes a production bug from a raw report and stack trace through root cause analysis, a tested fix, a reviewer-ready PR description and a short stakeholder update."
category: "Software Engineering"
profession: "Software Engineer"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["debugging", "bug-fix", "pull-request", "testing"]
variables: ["bug_report", "stack_trace", "relevant_code", "tech_stack"]
time_saved: "2–3 hours"
verified_date: "2026-12"
---
## Find the root cause
Rank hypotheses from the evidence before touching code. Run the confirmation step for the top hypothesis yourself before moving on.
~~~prompt
You are a senior engineer who finds root causes by reasoning from evidence.

Tech stack: {{tech_stack}}

Bug report (what users saw, frequency, when it started):
{{bug_report}}

Stack trace and logs:
```
{{stack_trace}}
```

Relevant code:
```
{{relevant_code}}
```

Produce:
1. **What failed**: one plain-language sentence.
2. **Ranked hypotheses**: table with columns # | Hypothesis | Evidence for | Evidence against | Confidence | How to confirm (specific query, breakpoint or test). 3–5 rows.
3. **Reproduction recipe**: the smallest steps or input that should trigger the bug.
4. **Mitigation now**: anything to do in production before a fix ships, or "none needed".

Do not invent code or config you were not shown; mark inferences "(assumption)" and name any file you need to see.
~~~

## Write the fix and tests
Get a minimal fix plus a regression test that fails before and passes after. Run the test locally to confirm.
~~~prompt
You are a senior engineer writing a minimal, safe fix. Stack: {{tech_stack}}.

Root cause analysis from the previous step:
{{previous_output}}

Relevant code:
```
{{relevant_code}}
```

Produce:
1. **Fix**: the changed code as a unified diff or complete functions. Change as little as possible; no unrelated refactors.
2. **Why this fixes the cause**: 2–3 sentences, including why it does not just hide the symptom.
3. **Regression test**: a runnable test in the project's framework that reproduces the bug, plus 2–4 edge-case tests around it.
4. **Other call sites**: places that likely share the bug, with a recommendation to fix now or file a follow-up.

Rules: never fix by catching and ignoring the exception; keep behaviour unchanged for all inputs that worked before.
~~~

## Write the PR description
Produce a description a reviewer can approve without a meeting. Check the testing section matches what you actually ran.
~~~prompt
You are writing a pull request description for the fix below. The audience is a reviewer who has not seen the bug.

Fix, tests and analysis from the previous step:
{{previous_output}}

Original bug report:
{{bug_report}}

Write Markdown with these sections:
1. **Title**: imperative, under 70 characters (e.g. "Fix null order total when cart has only gift cards").
2. **Problem**: 2–3 sentences: user impact and when it started.
3. **Root cause**: 2–4 sentences, technical and specific.
4. **Fix**: bullets describing each change.
5. **Testing**: checklist of tests added and manual checks, with unchecked boxes for anything the author still must run.
6. **Risk and rollback**: risk level (Low/Med/High) with reason, and how to roll back.
7. **Follow-ups**: linked tickets to create for other call sites or cleanups.

Under 350 words. No filler like "This PR aims to".
~~~

## Update stakeholders
Close the loop with support and product in plain language. Adjust the ETA to your actual deploy schedule.
~~~prompt
You are an engineer writing a short status update about a production bug fix for non-engineers (support, product, account managers).

PR description from the previous step:
{{previous_output}}

Write two versions:
1. **Slack update** (max 80 words): what was broken, who was affected, current status, when the fix will be live, and whether customers need to do anything.
2. **Support macro** (max 120 words): customer-facing text support can send to affected users. Apologize once, explain in plain language with no internal jargon, and state any action the customer should take.

Do not overstate certainty: if the fix is not yet deployed, say "fix is ready and scheduled for release", not "fixed".
~~~
