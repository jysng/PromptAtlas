---
title: "Update a Policy for a New Regulation"
description: "Moves a compliance team from new regulatory text to a cited obligations register, a policy gap analysis, revised policy language and an employee training quiz."
category: "Legal & Compliance"
profession: "Legal & Compliance"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["regulatory-change", "policy-update", "gap-analysis", "compliance-training"]
variables: ["regulation_text", "internal_policy", "organization_context", "employee_audience"]
time_saved: "6–8 hours"
verified_date: "2026-12"
---
## Extract the obligations
Turn the regulation into a cited obligations register. Counsel should confirm applicability before the team acts on it.
~~~prompt
You are a regulatory compliance analyst. Extract the obligations from the regulation text below for this organization. Not legal advice.

Organization context: {{organization_context}}

Regulation text:
{{regulation_text}}

Produce:
1. **Obligations register**: # | Article/section | Obligation (short verbatim quote) | Who it applies to | Deadline or effective date | Likely applies to us? (Yes / No / Unclear, with reason).
2. **Definitions that drive scope**: quoted, with why they matter.
3. **Penalties and enforcement** provisions, quoted.
4. **Applicability questions for counsel**.

Work only from the text supplied, not from memory; regulations change. Mark interpretations "(interpretation)".
~~~

## Run the gap analysis
Compare the policy against each obligation. Treat a policy statement as a starting point; operational evidence is still needed.
~~~prompt
You are a compliance analyst. Compare our internal policy to the obligations register below.

Obligations register from the previous step:
{{previous_output}}

Internal policy:
{{internal_policy}}

Produce:
1. **Coverage table**: Obligation # | Regulation reference | Policy section and quoted text (or "no matching text") | Coverage (Full / Partial / None) | Gap.
2. **Gap register**: Gap | Severity (High/Medium/Low) with reason | Remediation action | Owner role | Evidence of compliance needed | Target date relative to the effective date.
3. **High-severity items for counsel review**, each with the specific question.

Cite both documents on every row. Add the line: "Not legal advice; confirm High-severity gaps with counsel."
~~~

## Draft the revised policy language
Get insertable policy text for each gap. Route the draft through your policy owner and legal approval process.
~~~prompt
You are a policy writer for a compliance team at: {{organization_context}}. Draft revised policy language to close the gaps below.

Gap analysis from the previous step:
{{previous_output}}

Current policy (for style and numbering):
{{internal_policy}}

Produce:
1. **Change table**: Policy section | Current text (quoted, or "new section") | Proposed text | Gap closed | Regulation reference.
2. **Full revised sections**, written in the policy's existing style and numbering, clear enough for employees to follow (who, what, when, how to escalate).
3. **Change log summary** (5–8 bullets) for the policy owner.
4. **Open items**: anything that needs a business decision or counsel input before finalizing.

Do not add obligations beyond what the regulation and gaps require. Footer: "Draft for legal review. Not legal advice."
~~~

## Build the training quiz and announcement
Prepare employee-facing materials for rollout. Check that every answer is supported by the final approved policy wording.
~~~prompt
You are a compliance training designer. Using the revised policy sections below, create rollout materials for {{employee_audience}}.

Revised policy from the previous step:
{{previous_output}}

Produce:
1. **Announcement email** (under 200 words): what changed, why, what employees must do differently, and where to ask questions.
2. **Quiz**: 8 questions, at least 6 scenario-based, multiple choice (A–D) with plausible distractors.
3. **Answer key**: # | Correct answer | Explanation | Policy section cited (quoted phrase).
4. **Manager talking points**: 4 bullets for team meetings.

Every answer must come from the policy text. Use neutral, inclusive scenarios. No trick questions. Footer: "Training material only; not legal advice."
~~~
