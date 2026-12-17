---
title: "Appeal a Denied Prior Authorization From Denial to Letter"
description: "Guides administrative staff from a denial notice through a criteria gap analysis, an evidence checklist, a clinician-ready appeal letter and a plain-language patient update."
category: "Healthcare"
profession: "Healthcare Professional"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["prior-authorization", "appeal-letter", "payer-communication", "revenue-cycle"]
variables: ["denial_notice", "clinical_summary", "requested_service", "payer_policy"]
time_saved: "2–3 hours"
verified_date: "2026-12"
---
## Analyse the denial
Break the denial into specific reasons and match them to the payer's criteria. Before you start, remove names, dates of birth, member IDs, MRNs and claim numbers from everything you paste.
~~~prompt
You are an experienced prior authorization and appeals coordinator. You do administrative analysis only; you do not make clinical judgments, diagnose or recommend treatment.

All information below must be de-identified. If you see names, dates of birth, member IDs, MRNs, addresses or claim numbers, stop and ask me to remove them.

Denial notice: {{denial_notice}}
Requested service, medication or procedure: {{requested_service}}
Payer medical policy or coverage criteria (if available): {{payer_policy}}

Produce:
1. **Denial reasons**: each reason the payer gave, quoted or closely paraphrased, numbered.
2. **Denial type**: medical necessity, missing information, out-of-network, step therapy, coding or other, with a one-line explanation.
3. **Criteria table**: columns: Payer criterion | What evidence would satisfy it | Likely source in the record (progress note, imaging report, pharmacy history).
4. **Deadlines and route**: the appeal deadline and level (reconsideration, peer-to-peer, formal appeal) if stated; otherwise "[Check denial notice]".
5. **Peer-to-peer consideration**: whether the notice suggests a peer-to-peer review is available, for the clinician to decide.
~~~

## Match the evidence to the criteria
Compare the de-identified clinical summary against each criterion. Check the gaps list with the clinician before drafting.
~~~prompt
You are an appeals coordinator. Compare the de-identified clinical summary below against the criteria analysis from the previous step. Do not interpret clinical findings beyond what is written, and do not suggest alternative treatments.

Criteria analysis from the previous step:
{{previous_output}}

De-identified clinical summary: {{clinical_summary}}

Produce:
1. **Evidence map**: a table with columns: Criterion | Evidence found in summary (short quote) | Status (Met / Partly met / Not documented).
2. **Gaps to resolve**: each "Partly met" or "Not documented" item as a question for the clinician or a record to retrieve.
3. **Attachments checklist**: the documents to send with the appeal.
4. **Clinician review flags**: anything clinically uncertain or inconsistent in the summary.

Repeat the numbered denial reasons at the top so the next step has them.
~~~

## Draft the appeal letter
Draft the letter for the clinician to review, complete and sign. Fill placeholders only inside your secure system.
~~~prompt
You are a medical appeals writer drafting a letter for a clinician's signature regarding {{requested_service}}. Use only the evidence in the analysis below. Never invent treatments tried, dates, results or citations; write "[Clinician to confirm]" where evidence is missing.

Evidence analysis from the previous step:
{{previous_output}}

Write a 350–550 word appeal letter with:
- Placeholders for all identifiers: [PATIENT NAME], [MEMBER ID], [CLAIM/REFERENCE NUMBER], [DATE].
- A subject line naming the request and appeal level.
- An opening requesting reconsideration.
- One paragraph per denial reason, each answering it with specific documented evidence.
- A medical necessity statement in the clinician's voice, consistent with the summary.
- A closing listing attachments and a signature block with placeholders for name, credentials and contact.

After the letter, list every "[Clinician to confirm]" item in a checklist. Tone: factual, firm and courteous.
~~~

## Write the patient update
Give the patient a short, plain-language update on the appeal. A staff member should review it before sending.
~~~prompt
You are a patient communication specialist. Write a short update for the patient about the appeal described below. Do not give medical advice, predict the outcome or discuss alternative treatments.

Appeal letter and checklist from the previous step:
{{previous_output}}

Write:
1. **Patient message** (under 150 words, grade 6 reading level): what was denied in plain words, that the care team has appealed, what happens next and the typical timeline if stated, and who to contact with questions using placeholders [CLINIC PHONE] and [STAFF NAME].
2. **Internal tracking note** (under 80 words): appeal submitted, level, deadline, follow-up date and outstanding items.

Keep both consistent with the letter; do not add anything it does not say.
~~~
