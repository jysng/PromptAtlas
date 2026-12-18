## Input: denial_notice
Your request for a continuous glucose monitor (CGM) system, sensors and reader (HCPCS E2103 / A4239), has been denied. Reason: The member does not meet coverage criteria. Documentation does not show (1) the member uses insulin, or (2) a history of problematic hypoglycemia. You may request a peer-to-peer review within 14 days or submit a first-level written appeal within 180 days of this notice. Standard appeals are decided within 30 days.

## Input: clinical_summary
Adult with type 2 diabetes for 12 years. On basal insulin glargine 28 units nightly since last year, plus metformin. A1c 8.4% three months ago. Patient-reported fingerstick log shows 3 readings under 54 mg/dL in the past 2 months, one overnight episode requiring help from a family member (glucose gel given). Clinician note: "Level 2 and one level 3 hypoglycemic event on basal insulin. CGM indicated for safety and titration."

## Input: requested_service
Continuous glucose monitor system with sensors (HCPCS E2103, A4239)

## Input: payer_policy
CGM is covered for members with diabetes who (a) are treated with insulin, OR (b) have a history of problematic hypoglycemia, defined as recurrent level 2 events (glucose under 54 mg/dL) or at least one level 3 event requiring third-party assistance. A face-to-face visit within the prior 6 months must be documented.

## Output
*Earlier steps found both denial reasons are contradicted by the record: insulin glargine is documented, and so are recurrent level 2 lows plus one level 3 event. The first-level written appeal was drafted with two items for the clinician to confirm: the date of the last face-to-face visit and attaching the glucose log.*

### 1. Patient message

Hello [PATIENT NAME],

We want to update you about your continuous glucose monitor (the small sensor that checks your blood sugar all day).

Your health plan said no to covering it. They said your records did not show that you use insulin or have had low blood sugar.

Your care team has sent an appeal. This is a letter asking the plan to look again. It explains that you take insulin and have had low blood sugar, including one time you needed help.

The plan usually decides within 30 days. We will call you when we hear back.

If you have questions, call [STAFF NAME] at [CLINIC PHONE].

Thank you,
[CLINIC NAME]

*(112 words)*

### 2. Internal tracking note

First-level written appeal submitted [DATE] for CGM system and sensors (E2103, A4239). Denial reasons: insulin use and hypoglycemia history not documented; both addressed. Appeal deadline 180 days from notice; decision expected within 30 days. Follow up [DATE + 30 days]. Outstanding: confirm last face-to-face visit date; attach glucose log. Peer-to-peer (14-day window): clinician to decide.

*(55 words)*
