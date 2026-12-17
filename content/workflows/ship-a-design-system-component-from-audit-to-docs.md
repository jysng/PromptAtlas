---
title: "Ship a Design System Component From Audit to Docs"
description: "Consolidates inconsistent UI patterns into one design system component by auditing existing variants, writing the spec, checking accessibility and producing usage documentation."
category: "Product & Design"
profession: "Designer"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["design-system", "component-spec", "accessibility", "documentation"]
variables: ["component_name", "existing_variants", "design_tokens", "platforms"]
time_saved: "5–7 hours"
verified_date: "2026-12"
---
## Audit the existing variants
Inventory every version of the pattern currently in the product and decide what to keep. Confirm the inventory matches what you see in production before moving on.
~~~prompt
You are a design systems designer. Audit the existing implementations of a UI pattern that we want to consolidate into one component.

Component to create: {{component_name}}
Platforms: {{platforms}}
Existing variants found in the product (where they appear, what they look like, how they behave):
{{existing_variants}}

Produce:
1. **Inventory table**: # | Where used | Visual differences | Behavior differences | Likely reason it exists.
2. **True variants vs. drift**: which differences serve a real purpose and which are accidental inconsistency.
3. **Proposed variant set**: the minimum set of variants and sizes that covers every legitimate use case, with a mapping from each old instance to its new variant.
4. **Migration risk**: instances that will change visibly for users, and any that cannot be mapped cleanly.

Do not invent instances that are not in the input.
~~~

## Write the component spec
Turn the agreed variant set into a buildable spec. Check that every value uses a token; anything marked "Needs token" goes to your system review.
~~~prompt
You are a design systems designer writing a spec engineers can build from. Use the audit below.

Audit from the previous step:
{{previous_output}}

Design tokens available: {{design_tokens}}

Spec sections:
1. **Overview**: purpose, "Use when", "Don't use when".
2. **Anatomy**: numbered parts, required or optional.
3. **Variants and sizes**: table: Variant | Purpose | Token differences.
4. **States**: table: State | Visual change | Tokens (default, hover, focus, active, disabled, loading, error as relevant).
5. **Behavior**: interactions, responsive rules, truncation, motion.
6. **Props / API suggestion**: Prop | Type | Default | Notes.

Use only the tokens given; flag missing ones as "Needs token". Mark undecided behavior "(proposed)".
~~~

## Check accessibility
Stress-test the spec for accessibility before engineering starts. Add the resulting requirements to the spec itself.
~~~prompt
You are an accessibility specialist. Review the component spec below against WCAG 2.2 AA for {{platforms}}.

Spec from the previous step:
{{previous_output}}

Output:
1. **Issues table**: # | Part or state | Issue | WCAG criterion (number and name) | Fix.
2. **Keyboard model**: table: Key | Action, plus focus entry, exit and trapping rules.
3. **Screen reader requirements**: role, accessible name source, state announcements, and any live region needs.
4. **Visual requirements**: focus indicator, minimum target size, contrast requirements per state (show ratios if token hex values are given).
5. **Updated spec**: the full spec from the previous step, with any fixes applied and a new "Accessibility" section added, ready to paste into your docs.

Cite real criteria only. List anything that must be verified in code as "Test in build".
~~~

## Write the usage documentation
Produce the docs page product designers will read. Add real screenshots from your design file before publishing.
~~~prompt
You are a content designer for a design system documentation site. Write the usage page for {{component_name}} using the spec and accessibility review below.

Accessibility review and updated spec from the previous step:
{{previous_output}}

Page sections:
1. **Intro**: one sentence on what it is and when to reach for it.
2. **When to use / When not to use** (with the alternative component).
3. **Variants**: one short paragraph per variant with an example use case.
4. **Content guidelines**: label length, capitalization, and 3 do/don't pairs.
5. **Accessibility**: 4–6 plain-language bullets for designers.
6. **Migration notes**: how teams should replace these old variants: {{existing_variants}}
7. **Changelog entry**: one line for version 1.0.

Under 600 words. Plain, direct language; no adjectives like "beautiful" or "seamless".
~~~
