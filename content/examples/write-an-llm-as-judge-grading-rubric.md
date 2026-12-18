## Input: task_description
Our sales assistant at Corvel (B2B payroll software) reads a sales call transcript and writes a CRM summary for the account record. Input: transcript with speaker labels and the meeting date. Output: a short summary that the account executive pastes into the CRM.

## Input: quality_criteria
- Lists every next step with an owner and a date (or "no date agreed").
- Captures the customer's objections or concerns, if any were raised.
- No facts that aren't in the transcript (pricing, headcount, competitors, dates).
- Under 120 words.
- Neutral, factual tone; no sales hype ("great call!", "very excited").

## Input: example_outputs
A (rated good): "Discussed payroll for 240 staff across 2 entities. Concern: migration timing before April year-end. Next steps: Lena (Corvel) sends migration plan by 14 Feb; Marcus (customer) confirms entity list, no date agreed."
B (rated bad): "Fantastic call! Marcus loved the demo and is ready to move ahead. They have 300 employees and are leaving Paywise. Next step: follow up soon." Reviewer: invented headcount and competitor, no owner/date, hype.
C (rated borderline): Accurate and neutral, lists both next steps, but omits the concern about April timing.

## Output
### 1. Criteria table
| Criterion | Definition | Scale | Weight | Example of a fail |
|---|---|---|---|---|
| next_steps | Every next step in the transcript appears with an owner and a date or "no date agreed" | Pass/fail | Must pass | "Follow up soon" |
| objections | Every concern the customer raised is captured; passes if none were raised and none are listed | Pass/fail | Must pass | Omits the April timing worry (C) |
| grounded | No fact absent from the transcript | Pass/fail | Must pass | "300 employees" when 240 was said (B) |
| length | Under 120 words | Pass/fail (code check) | Must pass | 140-word summary |
| tone | Neutral and factual, no hype or judgement of the customer's enthusiasm | Pass/fail | Must pass | "Fantastic call!" |

All binary: each is a yes/no question a reviewer can answer from evidence, and a wider scale would let a case like C land anywhere from 5 to 8 out of 10 depending on the grader. Length is better checked in code; it stays in the judge only as a fallback.

### 2. Judge prompt
```
You are grading a CRM call summary written by an AI assistant for Corvel, a payroll software company. Grade ONE summary against the transcript it was written from.

<transcript>
{input}
</transcript>

<summary>
{output}
</summary>

Grade each criterion independently. For each one, first quote the exact evidence from the summary and, where needed, the transcript. Then give a score of 1 (pass) or 0 (fail).

Criteria:

1. next_steps
   1 = every next step agreed in the transcript appears in the summary with an owner (a named person or company) and either a date or "no date agreed".
   0 = any next step is missing, has no owner, or has a vague time ("soon", "later") when a date was agreed.

2. objections
   1 = every concern, risk or objection the customer raised appears in the summary. If the customer raised none, the summary lists none.
   0 = any customer concern is missing, or the summary lists a concern the customer did not raise.

3. grounded
   1 = every fact in the summary (numbers, names, dates, products, competitors, prices) is stated in the transcript.
   0 = any fact is not in the transcript or contradicts it. One invented fact is a fail.

4. length
   1 = fewer than 120 words.
   0 = 120 words or more.

5. tone
   1 = neutral and factual.
   0 = contains hype, exclamation marks, or claims about feelings the customer did not state ("loved the demo", "very excited").

Rules:
- Do not reward length, detail or confident wording. A short summary that meets every criterion passes.
- Judge only what is written. Do not assume the AE will fill gaps.
- If the transcript is ambiguous about whether something is a next step, treat it as a next step only if someone agreed to do it.

Return only this JSON:
{"next_steps": {"evidence": "...", "score": 0},
 "objections": {"evidence": "...", "score": 0},
 "grounded": {"evidence": "...", "score": 0},
 "length": {"evidence": "word count: N", "score": 0},
 "tone": {"evidence": "...", "score": 0},
 "overall_pass": false}

overall_pass is true only if every score is 1.
```
(About 340 words.)

### 3. Anchor examples
**Clear pass (A)**
```json
{"next_steps": {"evidence": "Lena sends migration plan by 14 Feb; Marcus confirms entity list, no date agreed", "score": 1},
 "objections": {"evidence": "Concern: migration timing before April year-end", "score": 1},
 "grounded": {"evidence": "240 staff, 2 entities, 14 Feb all in transcript", "score": 1},
 "length": {"evidence": "word count: 32", "score": 1},
 "tone": {"evidence": "no hype", "score": 1}, "overall_pass": true}
```
**Clear fail (B)**: next_steps 0 ("follow up soon", no owner), objections 0 (April concern missing), grounded 0 ("300 employees", "leaving Paywise"), length 1, tone 0 ("Fantastic call!"); overall_pass false.

**Borderline (C)**: all criteria 1 except objections 0 (omits April timing); overall_pass false. This anchors that "accurate but incomplete" fails.

### 4. Validation plan
- Collect **80** human-labelled summaries: 40 random, 40 from low-rated or edited ones. Two AEs label each independently; resolve disagreements first.
- Compute **Cohen's kappa per criterion** between judge and the agreed human label; target **≥ 0.6** on every criterion, **≥ 0.8** on grounded.
- If agreement is low: read the disagreements, tighten the anchor wording for that criterion, add a borderline example, and re-run on a fresh 30 so you don't overfit.

### 5. Known judge biases
- **Verbosity**: longer summaries look "complete". Mitigated by the explicit rule and by checking length in code.
- **Self-preference**: if the judge is the same model as the writer, it may miss its own invented facts. Use a different model family for the judge, or verify grounded with a second pass.
- **Leniency on omissions**: judges spot wrong facts more easily than missing ones. Track objections and next_steps disagreement separately.

**Optional criteria** (not in the brief): deal stage noted; decision-makers named.
