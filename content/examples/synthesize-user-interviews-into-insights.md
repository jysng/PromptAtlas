## Input: research_goal
Why do small restaurant owners stop using Platewise's inventory counts after the first month, and what would make weekly counting stick?

## Input: interview_notes
P1: Counts on Sunday nights after close. "By the time I'm counting it's midnight and I just want to go home." Stopped after week 3. Uses the app for ordering still.
P2: Kitchen manager does counts. Likes the app. Problem is the item list: "half the list is stuff we don't stock anymore so it takes forever." Never cleaned it up, didn't know how.
P3: Still counting weekly. Counts only the top 30 expensive items. "I don't need to count salt. I need to know where my brisket went."
P4: Stopped. "I never saw what the count told me. It just went into a void." Didn't know there was a variance report.
P5: Counts on paper first, then types it in. "My phone's covered in flour, I'm not touching it in the walk-in." Gave up after 2 weeks of double entry.
P6: Still counting. Uses a tablet mounted in the storeroom. Says variance report caught a staff member over-portioning steak. "That one report paid for the year."
P7: Stopped. Item list too long, 400+ items. "It was 90 minutes every week. Nobody has 90 minutes."
P8: Stopped after week 1. Wanted the app to count from invoices automatically. "Why do I have to count anything if you have my invoices?"

## Input: participant_list
P1: owner, single-location burger bar, 12 staff
P2: owner, single-location Italian restaurant, 20 staff (kitchen manager counts)
P3: owner, BBQ restaurant, 2 locations, 35 staff
P4: owner, cafe, 8 staff
P5: chef-owner, bistro, 15 staff
P6: owner, steakhouse, 2 locations, 40 staff
P7: owner, Mexican restaurant, 18 staff
P8: owner, juice bar, 6 staff
Still counting weekly: P3, P6. Stopped: the other six.

## Output
### 1. Top-line summary
- **Counting takes too long because the item list is too long.** P7 described 90-minute counts and P2 a list full of items they no longer stock; P3, one of only two still counting, keeps it to 30 items.
- **Owners stop when they don't see what the count tells them.** The one participant who saw the variance report catch a real loss called it the reason the product pays for itself.
- **Phone-based counting doesn't fit kitchen conditions.** Dirty hands, cold walk-ins and late nights push people to paper or to quitting.

### 2. Insights table

| # | Insight | Participants | Strongest quote | Segment differences |
|---|---|---|---|---|
| 1 | Long item lists make counts too slow to repeat weekly | 3 of 8: P2, P3, P7 | "It was 90 minutes every week. Nobody has 90 minutes." (P7) | P3 is the counter-example: still counting by limiting to 30 items |
| 2 | Users who see a clear result from the count keep counting; those who don't, stop | 2 of 8: P4, P6 (signal) | "That one report paid for the year." (P6) | Both multi-location owners kept counting; all six single-location owners stopped |
| 3 | Counting on a phone conflicts with kitchen conditions | 2 of 8: P5, P6 (signal) | "My phone's covered in flour, I'm not touching it in the walk-in." (P5) | P6 solved it with a mounted tablet |
| 4 | Counting gets pushed to the end of the night, when energy is lowest | 1 of 8: P1 (signal) | "By the time I'm counting it's midnight and I just want to go home." (P1) | Too thin to generalize |

Insights 2–4 rest on one or two participants each and need more evidence before they drive roadmap decisions.

### 3. Jobs and pain points
- **Find out where money is leaking** (P3, P6). Stuck when they don't know the variance report exists (P4).
- **Keep the count short enough to do every week** (P2, P3, P7). Stuck on old or irrelevant items and no obvious way to remove them (P2).
- **Record counts where the stock is** (P5, P6). Stuck when the only device is a personal phone (P5).

### 4. Surprises and contradictions
- **Ordering survives when counting doesn't.** P1 stopped counting but still orders through the app, so churn from counting isn't the same as churn from the product.
- **Fewer items works better than complete counts.** P3 counts only 30 high-value items and is one of the two still counting. This challenges our default of importing every invoice item.
- **P8 rejects counting as a concept.** Wants automatic stock levels from invoices, which can't account for waste or theft, the very things P6 valued.

### 5. Feature requests heard

| Request | Who asked | Underlying need |
|---|---|---|
| Calculate stock from invoices, no counting | P8 | Avoid manual effort altogether |
| Easier way to clean up the item list | P2 (implied) | Shorter, relevant counts |
| Count only key items (already possible manually) | P3 (behavior, not a request) | Focus on items that cost money |

### 6. Recommended actions
1. **Build:** a "quick count" mode that suggests the top 30 items by spend, with full counts optional. *(Insight 1)*
2. **Build:** show the variance result immediately after a count is submitted, in money terms. *(Insight 2)*
3. **Explore:** a tablet or shared-device counting mode with large tap targets. *(Insight 3)*
4. **Explore:** archive suggestions for items not ordered in 60 days. *(Insight 1)*
5. **Monitor:** whether users who stop counting keep ordering, to size the risk correctly. *(Surprise 1)*

### 7. Gaps
- **Kitchen managers and staff who do the counting** were represented only through P2's description. Interview 3–4 of them directly.
- **Users who never started counting** weren't included; their reasons may differ.
- **Time per count** is self-reported. Pull median count duration and item-list length from product data to check Insight 1.
- **Larger groups (3+ locations)** weren't interviewed; don't apply these findings to them yet.
