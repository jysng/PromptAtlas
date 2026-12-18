## Input: role_and_competencies
Senior Backend Engineer, Payments team (Glenmore Bank digital). Competencies: system design, coding quality, incident ownership, collaboration. Scale 1–4 (3 = meets bar).

## Input: interviewer_feedback
Scheduled: Coding (Tomás, Staff Eng), System design (Aisha, Principal Eng), Behavioural (Rhys, Eng Manager), Payments domain (Lena, Senior Eng).

Tomás, Coding, 3: Solved the ledger reconciliation exercise in 35 of 45 min. Wrote tests unprompted for the duplicate-transaction case. Variable naming a bit loose. Missed one off-by-one on date boundaries, fixed when I hinted.

Aisha, System design, 2: Designed an idempotent payment API, good on idempotency keys. Didn't address what happens when the downstream card processor times out; when I asked, suggested retrying "a few times" without backoff or a dead-letter path. Didn't discuss data retention.

Rhys, Behavioural, 4: Great energy, really sharp, felt like one of us straight away. Told a strong story about leading the response to a 2-hour settlement outage at previous job: coordinated 3 teams, wrote the postmortem, drove 5 follow-up actions, 4 completed. Also older than most of the team, might find our pace odd but seemed fine. Strong hire.

Lena: no feedback submitted yet.

## Input: candidate_identifier
Candidate SB-4471

## Output
### 1. Snapshot
Candidate SB-4471 shows a positive signal on coding and incident ownership, but a below-bar signal on system design. That is critical for a payments role. Incident ownership is the strongest area, backed by a detailed outage example. The biggest concern is the handling of failures in distributed payment flows. The payments domain interview has no feedback yet.

### 2. Competency summary

| Competency | Ratings by interviewer | Consensus | Key evidence |
|---|---|---|---|
| System design | Aisha: 2 | Weak | Designed idempotent API with keys (Aisha). No plan for processor timeouts; suggested retrying "a few times" with no backoff or dead-letter path. Data retention not discussed |
| Coding quality | Tomás: 3 | Strong | Solved the exercise in 35 of 45 min; wrote tests for duplicates unprompted. Off-by-one on date boundaries fixed after a hint (Tomás) |
| Incident ownership | Rhys: 4 | Strong | Led response to a 2-hour settlement outage across 3 teams; wrote the postmortem; drove 5 follow-ups, 4 completed (Rhys) |
| Collaboration | Rhys: 4 (overall) | Mixed | Coordinated 3 teams in the outage (Rhys). No other interviewer assessed it directly, and Rhys's rating mixes evidence with impressions (see flags) |

### 3. Points of disagreement
- **Overall signal: Rhys "Strong hire" vs Aisha 2 on design.**
  - Rhys's case is the outage leadership.
  - Aisha's case is the gaps in failure handling.
  - These measure different competencies, so they don't directly contradict each other.
  - **Question to resolve it:** "How did the outage at their previous job relate to retries or timeouts, and what did the candidate change in the system afterwards?" Answering this could show whether their failure-handling knowledge goes deeper than the design interview showed.

### 4. Gaps
- **Payments domain (Lena):** feedback not submitted. Collect it before any decision.
- **Collaboration:** evidence comes from one story, in one interview. Close the gap with a reference check focused on working across teams.
- **System design:** a single data point. If the domain interview also raises concerns about failure handling, consider a 45-minute follow-up design session focused on resilience.

### 5. Bias and quality flags
Recommend excluding the following from the decision:
- **"Older than most of the team, might find our pace odd" (Rhys):** age is a protected characteristic and is not job-related. Exclude it entirely, and remind the panel of the guidance.
- **"Felt like one of us straight away" (Rhys):** culture-fit language with no job-related evidence.
- **"Great energy, really sharp" (Rhys):** trait words with no supporting evidence. They may be inflating the 4 (halo effect from a good rapport).
- **"Variable naming a bit loose" (Tomás):** acceptable as evidence, but minor. Weight it lightly.

### 6. Decision framing
**Case for hiring**
- Clear, documented incident leadership: a 2-hour outage, 3 teams, and 4 of 5 follow-ups completed.
- Solid coding with testing habits, finishing 10 minutes early.
- Understands idempotency, a core payments concept.

**Case against hiring**
- Retrying without backoff or a dead-letter path is a real risk in payment flows.
- Data retention wasn't considered, which matters in a regulated bank.
- Half the competencies rest on a single interviewer's evidence.

**What the hiring manager must weigh**
- Whether the failure-handling gap can be coached at senior level, or is a bar requirement for this team.
- Lena's domain feedback, which may confirm or offset the design concern.
- Rhys's rating once the non-job-related comments are set aside.
