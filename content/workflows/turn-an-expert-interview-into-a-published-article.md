---
title: "Turn an Expert Interview Into a Published Article"
description: "Converts an interview transcript into a story angle, an article draft with accurate quotes, a fact-check list and a quote-approval email to the source."
category: "Writing & Editing"
profession: "Writer & Content Creator"
models: ["Claude Sonnet 5.5", "Claude Opus 5.5", "GPT-4o"]
tags: ["interview", "journalism", "fact-checking", "thought-leadership"]
variables: ["interview_transcript", "expert_name_and_role", "publication_and_audience"]
time_saved: "3–5 hours"
verified_date: "2026-12"
---
## Find the story in the transcript
Pull the strongest angle and the best quotes from a long transcript. Check that each selected quote is verbatim before building on it.
~~~prompt
You are a features editor. Find the story in this interview.

Expert: {{expert_name_and_role}}
Publication and audience: {{publication_and_audience}}

Transcript:
{{interview_transcript}}

Produce:
1. **Three possible angles**, each with a one-sentence pitch and why this audience would care. Recommend one.
2. **Key quotes**: the 8–10 strongest quotes, copied verbatim with the approximate transcript location, tagged by theme.
3. **Claims to verify**: facts, numbers or names the expert stated that need checking.
4. **Gaps**: what the story needs that the interview does not cover (context, data, a second voice).

Never paraphrase inside quotation marks. Do not add anything the expert did not say.
~~~

## Draft the article
Write a draft around the recommended angle. Review that quotes are used in their original context.
~~~prompt
You are a writer for {{publication_and_audience}}. Draft an 800–1,100 word article based on the angle and quotes below, featuring {{expert_name_and_role}}.

Angle, quotes and gaps from the previous step:
{{previous_output}}

Rules:
- Lead with the most compelling idea, not with "I spoke to…".
- Use the verbatim quotes exactly as given; paraphrase other points and attribute them clearly ("she said", "according to").
- Do not change the meaning of a quote by cutting it; mark any trimmed quote with "…".
- Where the story needs context or data the interview lacks, write "[add: what's needed]" rather than inventing it.
- Include subheadings, a strong ending and a suggested headline.
~~~

## Build the fact-check list
Catch errors before the expert or readers do. Work through High-risk items first.
~~~prompt
You are a meticulous fact-checker. Extract every checkable claim from the draft below so a human can verify it.

Draft from the previous step:
{{previous_output}}

Original transcript for cross-checking quotes:
{{interview_transcript}}

Produce:
1. **Quote accuracy table**: # | Quote in draft | Matches transcript? (Exact / Trimmed / Altered / Not found) | Note.
2. **Fact-check table**: # | Claim (quoted) | Type (stat, date, name, title, causal claim) | Risk (High/Medium/Low) | Best source to verify.
3. **Attribution issues**: claims stated as fact that the expert only implied or offered as opinion.
4. **Placeholders still open**: every "[add: ...]" remaining.

Do not mark claims true or false from memory; this is a checklist.
~~~

## Request quote approval from the source
Send the expert a concise approval email. Only include quotes, not the full draft, unless your publication's policy says otherwise.
~~~prompt
You are the writer. Draft a short, professional email to {{expert_name_and_role}} asking them to confirm the accuracy of their quotes and attributed facts for an article in {{publication_and_audience}}.

Fact-check output from the previous step (use the quotes and attributed claims):
{{previous_output}}

Email requirements:
- Subject line under 60 characters.
- Thank them in one line, give the planned publish window as "[date]".
- List each quote and attributed claim numbered, exactly as it will appear.
- Ask them to confirm accuracy or flag factual errors by "[deadline]"; make clear that edits for accuracy are welcome but the article's framing is editorial.
- Under 200 words plus the list. Warm, direct, no flattery.
~~~
