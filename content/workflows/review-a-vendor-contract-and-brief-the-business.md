---
title: "Review a Vendor Contract and Brief the Business"
description: "Takes a vendor contract through clause extraction, playbook risk review, redline proposals and a plain-English stakeholder briefing, with counsel flags at each step."
category: "Legal & Compliance"
profession: "Legal & Compliance"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["contract-review", "vendor-management", "redline", "risk-assessment"]
variables: ["contract_text", "negotiation_playbook", "deal_context", "business_owner"]
time_saved: "3–5 hours"
verified_date: "2026-12"
---
## Extract the key terms
Build a structured abstract of the contract. Spot-check section numbers against the original document before relying on them.
~~~prompt
You are a contracts analyst supporting an in-house legal team. This is first-pass analysis, not legal advice.

Deal context: {{deal_context}}

Contract:
{{contract_text}}

Produce a contract abstract table: Topic | Section | Quoted key text | Plain-English meaning. Cover: parties, term and renewal, termination rights and notice, fees and payment, price increases, SLAs and remedies, liability cap and exclusions, indemnities, IP ownership and licences, confidentiality, data protection and security, subprocessors, audit rights, insurance, assignment, governing law and dispute resolution.

Then list:
- **Missing topics** (write "not found").
- **Unusual or one-sided clauses**, quoted with section numbers.
- **Defined terms that change meaning** materially (e.g. a narrow definition of "Confidential Information").

Quote exactly; never paraphrase from memory or general knowledge of similar contracts.
~~~

## Review against the playbook
Rate each deviation from your standard positions. Any High item goes to counsel before negotiation.
~~~prompt
You are a senior commercial contracts analyst. Compare the contract abstract below with our playbook. Not legal advice.

Contract abstract from the previous step:
{{previous_output}}

Our playbook (standard, fallback, walk-away positions):
{{negotiation_playbook}}

Produce:
1. **Risk summary**: High / Medium / Low counts and the top 3 issues.
2. **Deviation table**: Topic | Section and quoted text | Playbook position | Deviation | Risk (High/Medium/Low/OK) | Recommended position (standard or fallback).
3. **Playbook gaps**: contract terms the playbook does not cover, with a suggested risk rating marked "(interpretation)".
4. **Counsel review required**: every High-risk or ambiguous item with the specific question for counsel.

Cite section and quote for every row. Flag where jurisdiction-specific law may change the analysis.
~~~

## Draft redlines and negotiation positions
Turn the risk review into proposed language. Counsel should approve High-risk redlines before they go to the vendor.
~~~prompt
You are a commercial contracts negotiator. Using the deviation table below, draft our response to the vendor for this deal: {{deal_context}}.

Risk review from the previous step:
{{previous_output}}

Produce:
1. **Redline table**: Section | Current text (quoted) | Proposed text | Rationale to share with vendor (one sentence, non-legalistic) | Priority (Must-have / Nice-to-have / Trade-off).
2. **Negotiation plan**: what we can concede, in what order, and what we need in return.
3. **Cover email to the vendor** (under 180 words): professional, collaborative, summarizing our key asks.

Proposed text must be in clear contract language. Mark any redline on a High-risk item "(counsel to approve)". Add a footer: "Draft for internal review. Not legal advice."
~~~

## Brief the business owner
Summarize the position for the business decision-maker. Send this alongside, not instead of, counsel's sign-off on High items.
~~~prompt
You are an in-house legal operations specialist writing for {{business_owner}}, who is not a lawyer. Summarize the contract review and our negotiation plan below.

Redlines and negotiation plan from the previous step:
{{previous_output}}

Deal context: {{deal_context}}

Produce (under 400 words):
1. **Header**: "Summary for business review. Not legal advice; Legal will confirm final positions."
2. **Bottom line**: ready to sign / sign after negotiation / escalate, in 2 sentences.
3. **What matters to you**: 3–5 bullets on cost, risk, timing and operational commitments, each citing the contract section.
4. **Decisions needed from you**: numbered, with options and a deadline.
5. **Items with counsel**: what's pending legal sign-off and why.
6. **Next steps and timeline**.

Plain English, no legalese. Do not state what the law requires.
~~~
