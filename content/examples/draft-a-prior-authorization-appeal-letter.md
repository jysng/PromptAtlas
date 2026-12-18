## Input: denial_details
Prior authorization denied for lumbar MRI without contrast (CPT 72148). Reason 1: "Insufficient documentation of a 6-week trial of conservative therapy." Reason 2: "No red-flag symptoms documented that would warrant imaging before completion of conservative care." Denial dated [DENIAL DATE], reference [CASE NUMBER]. First-level appeal must be filed within 60 days.

## Input: clinical_summary
Adult patient, mid-50s, with low back pain radiating down the left leg below the knee for about 10 weeks. Completed 7 weeks of physical therapy (2x/week, 13 visits attended per PT discharge note); PT reports no meaningful improvement in pain or function, Oswestry score 46% at start and 44% at discharge. Took naproxen 500 mg twice daily for 6 weeks, stopped due to stomach upset. Short course of oral prednisone taper, partial relief for about 1 week only. Exam at last visit: positive straight-leg raise on the left at 40 degrees, decreased sensation over the left lateral foot, left ankle reflex diminished compared to right. Strength 5/5 throughout. No bowel or bladder symptoms, no fever, no history of cancer. Clinician note: "Persistent L5–S1 radicular symptoms with new objective neuro deficit, failed conservative care. MRI needed to evaluate for nerve root compression and determine candidacy for epidural steroid injection or surgical referral."

## Input: requested_service
MRI lumbar spine without contrast (CPT 72148)

## Input: payer_criteria
Lumbar spine MRI is considered medically necessary for low back pain with or without radiculopathy when ONE of the following is met: (a) red-flag findings (suspected cauda equina, cancer, infection, fracture, progressive neurologic deficit); OR (b) persistent radicular pain after at least 6 weeks of documented conservative therapy (e.g. physical therapy, NSAIDs, activity modification) AND the patient is a candidate for intervention (injection or surgery).

## Output
### 1. Criteria map (internal, not sent)

| Denial reason or criterion | Evidence from the summary | Status |
|---|---|---|
| Reason 1: 6-week conservative therapy trial not documented | 7 weeks of PT, 13 visits; naproxen for 6 weeks; prednisone taper. Oswestry 46% → 44% | Met (attach PT discharge note) |
| Reason 2: no red flags documented | No cauda equina, cancer, infection or fracture signs. New left sensory deficit and reduced ankle reflex | Partly met: deficit is documented, but "progressive" is not established |
| Criterion (b): persistent radicular pain after 6+ weeks | Radiating pain below knee for ~10 weeks; positive SLR at 40° | Met |
| Criterion (b): candidate for intervention | Clinician note: MRI to "determine candidacy for epidural steroid injection or surgical referral" | Met |
| Activity modification | Not mentioned | Not documented |

### 2. Appeal letter

**Subject: Request for reconsideration of prior authorization denial, MRI lumbar spine without contrast (CPT 72148)**

[PAYER NAME], Utilization Management Department
Re: [PATIENT NAME], Member ID [MEMBER ID], Case [CASE NUMBER], denial dated [DENIAL DATE]

To the reviewer:

I am writing to request reconsideration of the denial of a lumbar spine MRI without contrast for my patient. The denial cited two reasons. The enclosed records show that your policy's criterion (b) is met, and I address each reason below.

**Conservative therapy.** The denial states that a 6-week trial of conservative therapy was not documented. My patient completed 7 weeks of physical therapy, attending 13 sessions at twice weekly, as recorded in the enclosed PT discharge note. The Oswestry Disability Index was 46% at the start of therapy and 44% at discharge, showing no meaningful functional improvement. In addition, the patient took naproxen 500 mg twice daily for 6 weeks, stopping because of gastrointestinal side effects, and completed an oral prednisone taper with only about one week of partial relief. [Clinician to confirm: activity modification advice and dates of each therapy.]

**Clinical findings.** The denial states that no red-flag symptoms were documented. Your policy does not require red flags when criterion (b) is met: persistent radicular pain after at least 6 weeks of documented conservative therapy in a patient who is a candidate for intervention. My patient has had left-sided pain radiating below the knee for about 10 weeks. At the most recent exam there was a positive straight-leg raise on the left at 40 degrees, decreased sensation over the left lateral foot, and a diminished left ankle reflex compared with the right. [Clinician to confirm whether these deficits are new since the prior exam, which may also support criterion (a).]

**Medical necessity.** In my clinical judgment, these findings are consistent with persistent L5–S1 radicular symptoms with an objective neurologic deficit after failed conservative care. MRI is needed to evaluate for nerve root compression and to determine whether my patient is a candidate for an epidural steroid injection or surgical referral. Without imaging, I cannot plan either intervention safely.

I respectfully request that you overturn the denial and authorize CPT 72148. If a peer-to-peer discussion would help, please contact my office at the number below.

Sincerely,
[CLINICIAN NAME, CREDENTIALS]
[PRACTICE NAME] | [PHONE] | [FAX] | [NPI]

### 3. Attachments checklist
- PT discharge summary with visit count and Oswestry scores
- Medication history showing naproxen dates and discontinuation reason, and the prednisone taper
- Most recent office note with the neurologic exam
- Prior exam notes, if they show the deficit was absent earlier
- Copy of the denial letter and the payer policy cited

### 4. Gaps to resolve before sending
- **Activity modification** is listed in the policy but not documented. Was it advised, and when?
- **"New" deficit:** the note calls the neuro deficit new. Can the clinician confirm the earlier exam findings to support progression?
- **Dates:** add start and end dates for PT, naproxen and prednisone from the record.
- **Deadline:** file before the 60-day appeal window closes from [DENIAL DATE].
