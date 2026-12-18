## Input: design_context
Onboarding redesign for Ledgerleaf, a bookkeeping app for freelancers. Mid-fidelity Figma screens for the first-run flow: welcome, "connect your bank", choose business type, and an empty dashboard. Designer: Amara Osei. Critique held 10 December, 45 minutes.

## Input: critique_notes
Amara walked through the 4 screens.
Jonah (PM): bank connection on screen 2 is too early, people bail before they see any value. Data shows 38% drop at the current bank step.
Lucía (eng lead): bank provider requires the full-screen consent view, can't restyle that part. Also business-type choice changes the categories we set up, so it has to come before the dashboard.
Wei (design): love the illustration style. Dashboard empty state is just "No transactions yet", feels dead. Could show a sample dashboard?
Jonah: yes sample data idea is good, but worried people think it's their real data.
Sara (support): biggest ticket from new users is "what does business type mean for my taxes". Needs explanation on that screen.
Wei: the progress dots are hard to see, maybe a step counter "2 of 4".
Lucía: sample dashboard is fine technically, as long as it's clearly fake data.
Jonah and Wei disagree on whether to let people skip bank connection entirely. Jonah: skip is fine, we can nudge later. Wei: skipping means empty dashboard and they never come back.
Group agreed: move business type before bank connection.
Someone suggested adding receipt scanning to onboarding, out of scope for this release.
Amara will come back next Thursday with v2.

## Input: design_goals
1. Raise onboarding completion from 54% to 70% by end of Q1.
2. Users see a useful dashboard within 3 minutes of sign-up.
3. Must use the bank provider's standard consent screen.
4. Ship by 28 February.

## Output
### 1. Summary
The flow was well received overall, especially the visual style, but the bank connection step on screen 2 is the main problem: it comes before users see any value, and the current version of that step loses 38% of users. The group agreed to move business type before bank connection. Whether users can skip bank connection entirely is still open.

### 2. Feedback themes

**Order of steps and bank connection** *(Goals 1, 2, 3)*
- Jonah: connecting a bank on screen 2 is too early; 38% of users drop at the current bank step.
- Lucía: business type must come before the dashboard because it sets up categories.
- Lucía: the bank provider's full-screen consent view can't be restyled.

**Empty dashboard** *(Goal 2)*
- Wei: "No transactions yet" feels lifeless; suggested a sample dashboard.
- Jonah: supports sample data but is concerned users will mistake it for their real data.
- Lucía: sample data is technically fine if it's clearly marked as not real.

**Business type explanation** *(Goal 1)*
- Sara: the most common new-user support ticket asks what business type means for taxes; the screen needs an explanation.

**Progress visibility** *(Goal 1, indirectly)*
- Wei: progress dots are hard to see; suggested a "2 of 4" step counter.

**Visual style** *(no direct goal link)*
- Wei: likes the illustration style.

### 3. Decisions made
- Move business type before bank connection.

### 4. Action items

| # | Action | Priority | Owner | Linked theme |
|---|---|---|---|---|
| 1 | Reorder the flow so business type comes before bank connection | Must | Designer | Order of steps |
| 2 | Design a sample dashboard that is clearly labeled as example data, and test the labeling | Must | Designer | Empty dashboard |
| 3 | Add a short explanation of business type and its tax impact to that screen; confirm wording with support | Must | Designer | Business type explanation |
| 4 | Keep the bank consent step on the provider's standard screen; design only the screens before and after it | Must | Designer | Order of steps |
| 5 | Replace progress dots with a visible step counter, or make the dots more visible | Should | Designer | Progress visibility |
| 6 | Ask Jonah for drop-off data for each step of the current flow | Should | Designer | Order of steps |
| 7 | Bring v2 to the next critique | Must | Amara | All |

### 5. Disagreements to resolve
**Allow skipping bank connection?**
- Jonah: yes; nudge users to connect later.
- Wei: no; skipping leads to an empty dashboard and users don't return.
- *Suggested way to decide:* the sample dashboard (action 2) may change this, since skippers would no longer see an empty screen. Jonah, as PM, could make the call using return rates for users who skip, if the current product has a comparable skip path. Otherwise, test both versions with 5 users each before the 28 February ship date.

**Sample data mistaken for real data**
- Not a direct disagreement, but Jonah's concern is untested. *Suggested way to decide:* include the labeled sample dashboard in a quick 5-user test and ask what participants think the numbers are.

### 6. Parked ideas
- Receipt scanning during onboarding: out of scope for this release.

### 7. Questions to bring to the next review
1. Does the new order (business type → bank → dashboard) fit within the 3-minute goal? Time the v2 prototype.
2. Can we show the sample dashboard before the bank step, so users see value earlier?
3. What does the business-type explanation say, and has support reviewed it?
4. Do we have data on whether users who skip a setup step come back?
5. *(facilitator note)* Should the illustration style carry into the sample dashboard, or would it make the example look less like a real product?
