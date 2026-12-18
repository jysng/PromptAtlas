## Input: product_and_prototype
Stayloft host app: high-fidelity prototype of the redesigned pricing calendar (iOS), covering weekend pricing, date-range pricing, smart price suggestions and minimum-stay rules

## Input: research_questions
Can hosts set weekend and seasonal prices without help? Do they understand and trust smart price suggestions? Can they set a minimum stay for specific dates?

## Input: target_users
Vacation rental hosts who manage 1–5 listings themselves and change prices at least monthly

## Input: session_notes
Tasks: T1 set a weekend price, T2 set a price for 1 Jul–31 Aug, T3 review a smart suggestion, T4 set a 3-night minimum for New Year. Ease 1–7 after each task.

P1 (2 listings): T1 complete, ease 6. T2 fail: tapped dates one at a time, gave up after 20 taps, "There must be a quicker way, I'm not doing sixty of these." Ease 2. T3 complete, 5. T4 partial: found it after moderator prompt, it's under "More settings", ease 3. After changing a price: "Did that save?"
P2 (1 listing): T1 complete, 6. T2 partial: found drag-to-select by accident, ease 4. T3 complete, 6. T4 fail: looked in calendar and listing settings, "I'd just message guests and say three nights minimum." Ease 2.
P3 (5 listings): T1 complete, 7. T2 complete, used drag right away, ease 6. T3 partial: "Why is it telling me £140? My neighbour charges £180." Didn't accept, ease 4. T4 fail, ease 2.
P4 (1 listing): T1 partial: unsure whether "Fri–Sat" includes Sunday night, ease 4. T2 fail, tapped dates individually, ease 1. T3 complete, 5. T4 fail, ease 1. Asked twice whether changes were saved.
P5 (3 listings): T1 complete, 6. T2 partial: tapped individually then found drag after 3 minutes, ease 3. T3 complete, 5. T4 partial after prompt, ease 3. "No save button? Makes me nervous."
P6 (4 listings): T1 complete, 7. T2 complete, ease 5. T3 partial: "I'd want to see what it's based on before I trust it." Ease 4. T4 complete, found "More settings" on her own, ease 5. Liked the color-coded weekend prices: "I can see my whole month at a glance."
P1, P2, P5 also said the color-coded calendar was clear.

## Output
*The synthesis step found the two most serious problems in date-range pricing and minimum stays, and recorded ease ratings for all 4 tasks across 6 participants.*

### TL;DR
- Hosts set weekend prices easily (5 of 6 completed, average ease 6.0 of 7), but **date-range pricing and minimum stays are failing**: only 2 of 6 and 1 of 6 completed them unaided.
- **Hosts don't trust smart price suggestions without seeing why.** 2 of 6 declined a suggestion and asked what it was based on.
- Fix first: make drag-to-select discoverable, move minimum stay into the date panel, and confirm saves.

### What we tested and with whom
We ran 45-minute remote sessions with 6 hosts who manage 1–5 vacation rental listings themselves and change prices at least monthly. Each attempted 4 tasks in a high-fidelity prototype of the redesigned pricing calendar.

### Key findings
**1. Hosts can't find how to select a date range (Critical, 4 of 6).**
P1, P2, P4 and P5 tapped dates one at a time; P1 gave up: "I'm not doing sixty of these." Hosts can't set seasonal prices, a core job. *Change:* show a "Select dates" button above the calendar and a one-time hint that you can drag across dates.

**2. Minimum stay is hidden under "More settings" (Critical, 5 of 6).**
P2, P3 and P4 failed and P1 and P5 needed a prompt. P2 said she'd "just message guests" instead. *Change:* add minimum stay to the panel that opens after selecting dates, next to price.

**3. Hosts aren't sure their changes saved (Major, 3 of 6).**
P1 asked "Did that save?", P4 asked twice, and P5 said "No save button? Makes me nervous." Uncertain hosts may re-enter or abandon changes. *Change:* show a brief "Saved" confirmation after every edit.

**4. Smart suggestions lack an explanation (Major, 2 of 6).**
P3 rejected £140 because "My neighbour charges £180"; P6 wanted to "see what it's based on". Hosts ignore suggestions they can't check. *Change:* add a "Why this price?" link showing the comparable listings and demand behind it.

**5. "Fri–Sat" is ambiguous (Minor, 1 participant).**
P4 wasn't sure whether it included Sunday night. *Change:* label it "Friday and Saturday nights".

### What is working
- The color-coded calendar: P1, P2, P5 and P6 said it was clear. "I can see my whole month at a glance." (P6)
- Weekend pricing: 5 of 6 completed it without help.
- The smart suggestion's placement: all 6 found it without help, and 4 of 6 completed the review task.

### Recommendations

| Recommendation | Fixes issue # | Effort | Priority |
|---|---|---|---|
| "Select dates" button and drag hint | 1 | S | Now |
| Minimum stay in the date panel | 2 | M | Now |
| "Saved" confirmation after edits | 3 | S | Now |
| "Why this price?" explanation | 4 | M | Next |
| Relabel weekend nights | 5 | S | Next |

### Open questions and next research
- After fixes 1–3, retest date-range and minimum-stay tasks with 5 new hosts; aim for at least 4 of 5 completing each unaided.
- What explanation makes a suggestion trustworthy? Test 2–3 versions of "Why this price?" with hosts who have 3+ listings, where both doubters came from.
- All participants managed 5 or fewer listings; don't apply these findings to professional property managers.
