## Input: product_and_prototype
Tandem, a shared household budgeting app for couples. Testing a high-fidelity Figma prototype of the new "Shared goals" flow: creating a savings goal, inviting a partner to it, setting who contributes how much, and checking progress. Prototype covers the happy path plus one error (partner invite link expired).

## Input: research_questions
- Can people set up a shared goal and split contributions without help?
- Do they understand the difference between a "goal" and a "budget" in the app?
- Is the invite step clear for both the sender and the partner?
- Would couples actually use this instead of a joint savings account?

## Input: target_users
Couples who live together and share at least some expenses, aged 25–45, who currently track money in a spreadsheet, notes app or not at all

## Input: session_constraints
45-minute remote sessions over video, 6 participants, Figma prototype shared via link, one moderator and one note-taker. Sessions next Tuesday to Thursday.

## Output
### 1. Objectives

| Research question | Answered by tasks |
|---|---|
| RQ1: Can people create a shared goal and split contributions unaided? | 1, 3 |
| RQ2: Do they understand the difference between a goal and a budget? | 2, post-test Q1 |
| RQ3: Is the invite step clear for sender and partner? | 4, 5 |

**Flag:** "Would couples use this instead of a joint savings account?" is a behavior and preference question that a 45-minute prototype test can't answer reliably; people overstate future use. Explore it in follow-up interviews, or measure it with a beta cohort tracking goal contributions over 4 weeks.

### 2. Participants
**6 participants**, each one partner from a different couple.

**Must have:** lives with a partner; shares at least one regular expense (rent, groceries, bills); has a smartphone and uses a banking app.
**Must not have:** works in UX, fintech or banking; has used Tandem before; participated in a study in the last 6 months.

**Screener**
1. Do you live with a partner? *(Qualify: Yes)*
2. Which expenses do you share? *(Qualify: at least one of rent/mortgage, groceries, utilities)*
3. How do you keep track of shared money today? *(Qualify: spreadsheet, notes app, banking app only, or "we don't"; aim for a mix)*
4. Have you saved toward a specific goal with your partner in the last 2 years? *(Recruit at least 3 "Yes")*
5. Do you work in design, research, banking or financial technology? *(Qualify: No)*
6. Your age? *(Qualify: 25–45)*

### 3. Task scenarios

| # | Scenario (as read to participant) | Success criteria | Max time | RQ |
|---|---|---|---|---|
| 1 | "You and your partner want to save $3,000 for a trip to Lisbon next September. Use the app to start saving toward that." | Goal created with amount and date | 4 min | RQ1 |
| 2 | "Your partner asks whether this trip money will affect your monthly grocery spending in the app. Find out." | Participant explains goal is separate from the budget, pointing to where they saw it | 3 min | RQ2 |
| 3 | "You earn more than your partner, so you've agreed you'll put in 60% and they'll put in 40%. Set that up." | Split set to 60/40 | 5 min | RQ1 |
| 4 | "Your partner isn't in the app yet. Get them involved in this goal." | Invite sent by any channel | 3 min | RQ3 |
| 5 | "Now imagine you're your partner. You got this message, but it's been two weeks. Join the goal." (shows expired link) | Participant recovers by requesting a new link | 4 min | RQ3 |

### 4. Measures
- **Task success:** Complete (done unaided), Partial (done after one moderator prompt or with a wrong value corrected), Fail (gave up, over max time, or needed 2+ prompts).
- **Time on task**, from end of scenario reading to participant saying they're done.
- **Errors:** wrong path taken, wrong value entered, backtracking.
- **Post-task ease:** "How easy or difficult was that?" 1 (very difficult) to 7 (very easy).

**Post-test questions**
1. In your own words, what's the difference between a goal and a budget in this app?
2. What, if anything, would stop you from setting this up with your partner?
3. What was the most confusing moment?
4. Is there anything you expected to see that wasn't there?

### 5. Moderator script

**Timing (45 min)**
- 0–5: intro, consent, warm-up
- 5–8: think-aloud practice
- 8–34: tasks 1–5 (19 min max plus ease ratings and probes)
- 34–42: post-test questions
- 42–45: wrap-up and buffer

**Intro and consent:** "Thanks for joining. We're testing a design, not you, so there are no wrong answers. If something is confusing, that's useful for us. We'd like to record the screen and audio so the team can review it; recordings stay internal and are deleted after 90 days. Is that OK?"

**Think-aloud:** "As you go, please say what you're looking at, what you're trying to do and what you expect to happen. Let's practise: tell me what you'd do first on this home screen."

**Neutral prompts**
- "What are you expecting to happen?"
- "What are you looking for?"
- "What does that tell you?"
- "What would you do next if I weren't here?"
- If asked for help: "What would you try if you were on your own?"

**Wrap-up:** "That's everything. Is there anything else you'd like to tell us? Your $60 gift card will arrive by email within 2 days. Thank you."

### 6. Logistics checklist
- [ ] Pilot with a colleague on Monday; adjust timings.
- [ ] Recording on, consent captured on video.
- [ ] Note-taker fills the rainbow sheet live; moderator only moderates.
- [ ] Prototype reset to the home screen and goal data cleared between sessions.
- [ ] Separate prototype link for task 5 that opens on the expired-invite screen.
- [ ] 15-minute buffer between sessions.

### 7. Analysis plan
**Rainbow sheet:** rows are observations (tagged by task); columns are P1–P6, with a cell marked when that participant showed the behavior. Add columns for task success, time on task and ease rating per task.

**Severity scale**
- **Critical:** blocks task completion for 2 or more participants.
- **Serious:** causes major delay or an error the participant didn't notice.
- **Minor:** slows people down or causes hesitation but they recover.
- **Suggestion:** participant idea, not an observed problem.

Debrief for 15 minutes after each day and share a findings readout by the following Tuesday.
