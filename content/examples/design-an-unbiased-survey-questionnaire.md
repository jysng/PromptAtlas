## Input: research_objectives
1. Understand how members currently book classes and how satisfied they are with booking.
2. Find out how often members miss a class they booked, and why.
3. Gauge interest in a paid "priority booking" add-on.
4. Learn whether members would recommend the gym to a friend.

## Input: target_respondents
Active members of Ironleaf Fitness (6 gyms, about 9,000 members) who attended at least one class in the last 3 months. Invited by email from the member app, with a reminder after 4 days.

## Input: survey_constraints
Max 5 minutes. Typeform. English only. Anonymous, but we can pass gym location and membership type as hidden fields. Incentive: entry into a draw for 3 months' free membership.

## Output
### 1. Objective-to-question map

| Objective | Question numbers | Planned analysis |
|---|---|---|
| 1. Booking method and satisfaction | Q2, Q3, Q4 | % top-2-box satisfaction by gym and membership type; Q4 coded into themes |
| 2. Missed classes and reasons | Q5, Q6 | Frequency distribution; cross-tab of reasons by gym |
| 3. Interest in priority booking | Q7 | % "Very" or "Extremely interested"; cross-tab by attendance frequency (Q1). See flag below |
| 4. Likelihood to recommend | Q8 | Net Promoter Score by gym |

**Flag on Objective 3:** stated interest in a paid add-on overstates real uptake. Use Q7 to size interest only, then test real demand with a priced pilot or a "join the waitlist" button in the app.

### 2. Questionnaire

**Section A: Screener**

**Q1.** In the last 3 months, how many classes have you attended at Ironleaf?
- None → end survey with thanks
- 1–3
- 4–10
- 11 or more

**Section B: Booking**

**Q2.** How do you usually book a class? *(single choice)*
- Member app
- Website
- At reception
- By phone
- I don't usually book; I turn up
- Other (please specify)

**Q3.** How satisfied or dissatisfied are you with booking classes at Ironleaf? *(5-point scale)*
Very dissatisfied / Dissatisfied / Neither satisfied nor dissatisfied / Satisfied / Very satisfied / Don't know

**Q4.** What, if anything, would make booking classes easier for you? *(open text, optional)*

**Section C: Missed classes**

**Q5.** In the last 3 months, how often have you booked a class and then not attended? *(single choice)*
- Never → skip to Q7
- Once
- 2–3 times
- 4 or more times
- Don't remember → skip to Q7

**Q6.** What were the reasons you didn't attend? *(select all that apply; randomize order except last two)*
- Work or family commitments came up
- Felt unwell or injured
- Forgot I'd booked
- Class time changed
- Travel or transport problems
- Booked as a backup in case my first choice was full
- Other (please specify)
- Prefer not to say

**Section D: Priority booking**

**Q7.** Ironleaf is considering a "priority booking" option: for £5 a month, you could book classes 48 hours before other members. How interested, if at all, would you be? *(5-point scale)*
Not at all interested / Slightly interested / Moderately interested / Very interested / Extremely interested / Don't know

**Section E: Recommendation**

**Q8.** How likely are you to recommend Ironleaf to a friend or colleague? *(0–10, labeled "Not at all likely" to "Extremely likely")*

**Q9.** What is the main reason for your score? *(open text, optional)*

### 3. Bias review

| Q# | Risk | Fix applied |
|---|---|---|
| Q3 | Leading ("How satisfied are you…") | Balanced wording: "satisfied or dissatisfied", with a midpoint and "Don't know" |
| Q5 | Recall | Limited to the last 3 months, with concrete count ranges instead of "rarely/often" |
| Q6 | Social desirability (not wanting to admit forgetting) | Neutral list, "Prefer not to say" option, anonymous survey |
| Q6 | Order effects | Answer order randomized |
| Q7 | Loaded ("exclusive", "skip the queue") | Plain description with the price stated; "if at all" in the question |
| Q2 | Missing option | Added "I don't usually book; I turn up" and "Other" |

### 4. Length estimate
- Closed questions: Q1, Q2, Q3, Q5, Q6, Q7, Q8 = 7 questions ÷ 6 per minute = 1.2 minutes
- Open questions: Q4, Q9 = 2 questions × 1 minute = 2 minutes
- **Total: about 3.2 minutes**, within the 5-minute limit. Respondents who skip Q6 finish slightly faster.

Gym location and membership type come from hidden fields, so no demographic questions are needed.

### 5. Pilot checklist
1. All skip logic works: "None" on Q1 ends the survey; "Never" and "Don't remember" on Q5 skip Q6.
2. Hidden fields for gym and membership type are captured in the results.
3. Median completion time is under 5 minutes across 5 testers.
4. Testers can explain Q7's offer back in their own words.
5. Q6 options cover the testers' real reasons, with little use of "Other".
6. The survey displays correctly on mobile, where most members will open it.

### 6. Sample size note
For a ±10 percentage point margin of error at 95% confidence on a proportion, aim for about 100 completes per segment you plan to compare (for example, per gym). Across 6 gyms, that's about 600 completes. This assumes a simple random sample; members who answer surveys may be more engaged than average, so treat the results as directional.
