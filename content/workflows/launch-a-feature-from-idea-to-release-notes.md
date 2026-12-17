---
title: "Launch a Feature From Idea to Release Notes"
description: "Takes a feature idea through problem framing, a scoped spec, a launch checklist and customer-facing release notes, with each step building on the last."
category: "Product & Design"
profession: "Product Manager"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["launch", "spec", "release-notes", "go-to-market"]
variables: ["feature_idea", "product_context", "target_users", "launch_date"]
time_saved: "4–6 hours"
verified_date: "2026-12"
---
## Frame the problem
Pressure-test the idea before anyone writes a spec. Check that the problem statement names a real user and a measurable pain.
~~~prompt
You are a skeptical, experienced product lead. Help me decide whether this feature idea is worth building.

Product: {{product_context}}
Target users: {{target_users}}
Idea: {{feature_idea}}

Produce:
1. **Problem statement** in one sentence: "[user] struggles to [job] because [cause], which costs them [impact]."
2. **Evidence check**: what evidence would confirm the problem is real and frequent? List 3 signals and where to find each (support tickets, analytics event, interviews).
3. **Alternatives**: 3 cheaper ways to solve the same problem (including "do nothing"), with one-line trade-offs.
4. **Riskiest assumption** and the fastest test to validate it in under a week.
5. **Verdict**: Build / Test first / Drop, with a one-paragraph rationale.

Be direct. If the idea is weak, say so and explain why.
~~~

## Write the scoped spec
Turn the framed problem into a spec engineering can estimate. Review the scope table carefully; it is where most launches slip.
~~~prompt
You are a senior product manager. Using the problem framing below, write a one-page feature spec for {{target_users}}, targeting a launch on {{launch_date}}.

Problem framing from the previous step:
{{previous_output}}

Sections (Markdown):
1. **Summary** (2 sentences)
2. **Goals and non-goals** (3 each)
3. **User stories** (3–6, each with 2–3 testable acceptance criteria)
4. **Scope table**: Item | v1 / Later / No | Reason
5. **Success metrics**: one primary metric with target and timeframe, up to two guardrails
6. **Risks and dependencies** with owner role and mitigation
7. **Open questions**, each tagged Eng / Design / Legal / Data

Keep it under 600 words. Mark assumptions with "(assumption)". Cut anything that does not fit a launch on {{launch_date}}.
~~~

## Build the launch checklist
Get a concrete, owner-assigned checklist working back from the launch date. Paste it into your tracker.
~~~prompt
You are a launch manager. Create a launch checklist for the feature spec below, working back from {{launch_date}}.

Spec from the previous step:
{{previous_output}}

Output a Markdown table with columns: Week (relative to launch, e.g. "L-3") | Task | Owner role | Done when (a verifiable outcome).

Cover: engineering readiness (feature flag, monitoring, rollback plan), QA, design review, analytics events for the success metrics, docs and help center, support team briefing, legal or privacy review if user data is involved, marketing and in-app announcement, staged rollout plan, and a post-launch review at L+2 weeks.

After the table, list the 3 tasks most likely to slip and how to de-risk each.
~~~

## Write the release notes
Produce customer-facing copy in three lengths. Edit the tone to match your brand before publishing.
~~~prompt
You are a product marketer who writes plain, benefit-first release notes. Using the launch plan and spec below, write release notes for {{target_users}}.

Launch plan and spec from the previous step:
{{previous_output}}

Write three versions:
1. **In-app banner**: max 90 characters, leads with the benefit.
2. **Changelog entry**: title plus 3–4 sentences: what changed, who it helps, how to start using it, and any limitation users should know.
3. **Email or blog section**: about 150 words with a short headline, a before/after example, and one clear call to action.

Rules: no jargon or internal codenames, no superlatives ("revolutionary", "best-in-class"), and do not promise anything the spec marks as "Later".
~~~
