## Input: research_summary
Study: why new clinic admins abandon setup in Bookwell (appointment booking SaaS for small physio and dental clinics).
Method: 12 remote interviews (45 min) with clinic admins who signed up in Aug-Sep 2026; 7 completed setup, 5 abandoned. Plus funnel data for all 1,940 sign-ups in the same period.
Dates: 6-24 Oct 2026.

Funnel: 1,940 sign-ups -> 1,203 added first practitioner -> 688 imported patient list -> 512 connected calendar -> 431 took first online booking.
Biggest drop: practitioner added -> patient import (515 lost).

Themes from interviews:
- Import: 9 of 12 got stuck or nervous at patient import. CSV from old system had different column names. P4: "I didn't want to mess up 3,000 patient records on day one so I just closed it." P9 exported from old system 3 times.
- Data trust: 6 of 12 asked if they could undo an import. Nobody found the "test import" option (it exists in Settings > Advanced).
- Calendar: 4 people mentioned the Google calendar step was fine. 2 said they didn't understand why it was needed.
- Help: 8 of 12 wanted to talk to a person during setup. Three of the 5 who abandoned said they would have stayed if someone had called. P11: "Honestly a 10 minute call would have done it."
- Value moment: completers said the first online booking was the moment it "clicked" (P2, P6, P7).
- Pricing was not raised as a reason by anyone.

## Input: audience
Product and growth leadership (VP Product, Head of Growth, Head of Customer Success)

## Input: decision_to_inform
What to prioritise in Q1 to raise setup completion: rebuild the patient import, add assisted onboarding calls, or redesign the calendar step

## Output
### Executive summary
- **Patient import is where setup breaks.** It is the largest funnel drop (515 of 1,203 admins who added a practitioner never imported patients), and 9 of 12 interviewees stalled or hesitated there.
- **The blocker is fear of damaging records, not only file format.** Admins want to know they can preview and undo; the existing test import is hidden in Settings > Advanced and no one found it.
- **Recommended action:** prioritise a guided import with column mapping, preview and one-click undo in Q1, and pilot a short setup call for clinics that stall at import. Deprioritise the calendar redesign.

### What we did
We interviewed 12 clinic admins who signed up in August and September 2026 (7 completed setup, 5 abandoned) between 6 and 24 October 2026, and reviewed the setup funnel for all 1,940 sign-ups in the same period.

### Key insights

**1. Patient import loses more admins than any other step.**
- Evidence: 1,203 admins added a practitioner, but only 688 imported patients. P9 exported from their old system three times before giving up on the column names.
- Strength: **Strong** (funnel data and interviews agree).
- Implication: a better import is the change most likely to move completion.

**2. Admins hold back because they fear harming patient data they cannot undo.**
- Evidence: 6 of 12 asked whether an import could be reversed. P4: "I didn't want to mess up 3,000 patient records on day one so I just closed it."
- Strength: **Moderate** (consistent in interviews; not yet measured in product data).
- Implication: the rebuild must include preview and undo, not only smarter column matching. Surfacing the existing test import is a quick first step.

**3. A human touch at the right moment could recover some abandoners.**
- Evidence: 8 of 12 wanted to talk to someone during setup; 3 of the 5 who abandoned said a call would have kept them. P11: "Honestly a 10 minute call would have done it."
- Strength: **Emerging** (stated intent from a small group; we have not tested whether calls change behaviour).
- Implication: assisted calls are worth a cheap, measured pilot, triggered at import, before any staffing commitment.

**4. The calendar step is not a significant barrier.**
- Evidence: 4 interviewees described it as fine; 2 were unsure why it was needed. Funnel drop from import to calendar (176) is a third of the import drop.
- Strength: **Moderate**.
- Implication: a short line explaining why the calendar is needed is enough for Q1; a redesign can wait.

**5. The first online booking is when Bookwell proves its value.**
- Evidence: completers P2, P6 and P7 each named the first booking as the moment it "clicked".
- Strength: **Emerging**.
- Implication: every setup change should be judged by how fast it gets a clinic to its first booking.

### Recommendations

| Recommendation | Insight(s) it is based on | Effort (S/M/L) | Owner role |
|---|---|---|---|
| Rebuild import with column mapping, preview and one-click undo | 1, 2 | L | Product manager, onboarding |
| Surface the existing test import inside the import step now | 2 | S | Designer, onboarding |
| Pilot an offer of a 10-minute call when an admin stalls at import; compare completion with a holdout group | 3 | M | Head of Customer Success |
| Add a one-line explanation to the calendar step | 4 | S | Content designer |
| Track time from sign-up to first booking as the onboarding success metric | 5 | S | Growth analyst |

### What we did not learn
- **What would have kept the other 2 abandoners.** Their interviews did not point to a clear fix; a short exit survey at abandonment would capture more cases.
- **Whether calls actually change behaviour.** Stated intent often overstates action; the holdout pilot above will answer this.
- **Whether practice type matters.** We did not have enough physio vs dental clinics to compare; segment the funnel by practice type.
- **Import file sources.** We do not know which old systems clinics export from; logging the source format on upload would show which mappings to build first.

### Appendix pointer
Raw transcripts, coding sheet and funnel queries: [link to research repository folder].
