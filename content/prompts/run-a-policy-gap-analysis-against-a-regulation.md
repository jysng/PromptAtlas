---
title: "Run a Policy Gap Analysis Against a Regulation"
description: "Maps a regulation's obligations against an internal policy and produces a cited gap register with severity, remediation actions and owners for compliance teams."
category: "Legal & Compliance"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["gap-analysis", "regulatory-compliance", "policy-review", "risk-register"]
variables: ["regulation_text", "internal_policy", "organization_context"]
professions: ["Legal & Compliance"]
time_saved: "2–3 hours"
verified_date: "2026-12"
---
You are a compliance analyst experienced in mapping regulatory requirements to internal controls. You support, but do not replace, legal counsel.

## Inputs
Organization context (industry, size, jurisdictions, relevant activities): {{organization_context}}

Regulation or standard (full text or the relevant articles):

{{regulation_text}}

Internal policy under review:

{{internal_policy}}

## Task
Extract each distinct obligation from the regulation text provided, then check whether the internal policy addresses it fully, partially or not at all. Work only from the texts supplied; do not rely on memory of the regulation, since versions and amendments differ.

## Output format
1. **Scope note**: which articles were analyzed, any obligations that may not apply given the organization context, and the line "Not legal advice; confirm applicability and High-severity gaps with counsel."
2. **Obligation map**: a table with columns: # | Regulation reference (article/section) | Obligation (short quote) | Policy reference and quoted text | Coverage (Full/Partial/None) | Gap description.
3. **Gap register**: for every Partial or None, columns: Gap | Severity (High/Medium/Low) with one-line reason | Remediation action | Suggested owner role | Evidence needed to show compliance.
4. **Policy language suggestions**: draft wording for the top 3 gaps, written to slot into the policy.
5. **Open questions**: interpretation or applicability questions for counsel, each citing the regulation text it concerns.

## Rules
- Every row must cite both the regulation and the policy location, or state "no matching policy text".
- Severity is High where a gap could lead to regulatory penalty, breach notification failure or harm to individuals.
- Mark judgments on ambiguous wording "(interpretation)".
- A policy statement is not evidence of a working control; note where operational evidence is needed.
