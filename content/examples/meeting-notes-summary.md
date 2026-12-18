## Input: notes
Ops sync – mobile app v4.2 release, Thu 10 Dec
Attendees: Kofi (eng mgr), Rachel (QA), Imran (PM), Beatriz (support lead), Tomas (marketing)

- crash rate on v4.2 beta 1.9%, target <0.5% before release. mostly Android 12, image upload screen. Kofi thinks it's the new compression lib
- Rachel: regression pass 80% done, payments flows not tested yet, needs 2 more days
- release was planned 15 Dec. Imran: not shipping with this crash rate. agreed to move to 5 Jan (after code freeze over holidays)
- Tomas has the "new look" email going to 40k users on 15 Dec, needs to move. Will push to 6 Jan
- Beatriz: support getting tickets about the old app's login loop on iOS 18, ~30/week. Fix is in 4.2 so delay hurts. Asked if login fix can ship alone as 4.1.3. Kofi: possible, will check by Mon
- decided: roll back compression lib in beta and see if crashes drop
- Imran to update the release calendar + tell leadership
- Rachel to finish regression incl payments by Tue
- open: do we need app store review buffer for 4.1.3? nobody sure

## Input: audience
Leadership team who weren't in the meeting and want to know whether the release date changed and why

## Output
**Summary**
- The v4.2 mobile release moves from 15 December to **5 January**. The beta crash rate is 1.9% against a release target of under 0.5%, mostly on Android 12 on the image upload screen.
- The likely cause is the new image compression library; it will be rolled back in the beta to confirm.
- Regression testing is 80% done; payments flows still need testing.
- The delay also holds back a fix for an iOS 18 login loop that is generating about 30 support tickets a week. The team is checking whether that fix can ship separately as v4.1.3.
- The "new look" marketing email to 40,000 users moves from 15 December to 6 January.

**Decisions made**
- v4.2 will not ship with the current crash rate; the release date is now 5 January.
- Roll back the compression library in the beta and check whether crashes drop.
- The marketing email moves to 6 January.

**Action items**

| Owner | Task | Due date |
|---|---|---|
| Kofi | Confirm whether the login fix can ship on its own as v4.1.3 | Monday |
| Rachel | Finish regression testing, including payments flows | Tuesday |
| Imran | Update the release calendar and inform leadership | TBD |
| Tomas | Send the "new look" email (moved from 15 December) | 6 January |
| TBD | Find out whether v4.1.3 needs an app store review buffer | TBD |
