## Input: metric_name
Checkout conversion rate

## Input: metric_definition
Orders ÷ sessions with at least one item added to cart, per week (Mon–Sun). Orders come from the analytics "order_completed" event; sessions from "add_to_cart".

## Input: data_breakdown
Week of 1–7 Mar 2027 (prior) vs 8–14 Mar 2027 (current), by platform:
| Platform | Prior carts | Prior orders | Current carts | Current orders |
|---|---|---|---|---|
| Desktop web | 20,000 | 7,000 | 19,500 | 6,825 |
| Mobile web | 30,000 | 7,500 | 33,000 | 8,250 |
| iOS app | 15,000 | 6,000 | 15,200 | 6,080 |
| Android app | 15,000 | 5,400 | 15,300 | 3,825 |
Total: prior 80,000 carts / 25,900 orders; current 83,000 / 24,980.

## Input: known_events
- Android app 6.2 released Tue 9 Mar with a redesigned payment screen.
- Influencer campaign launched Mon 8 Mar, linking to the mobile website.
- No holidays or pricing changes. Data pipeline reported no delays.

## Output
### 1. Headline
Checkout conversion fell from 32.4% to 30.1% (−2.28 points, −7.0%), and about 94% of the drop comes from the Android app, where conversion fell from 36% to 25% after version 6.2.

### 2. Is it real?
- **Pipeline delays**: Checked in data. No delays reported.
- **Tracking changes**: Needs check. Android 6.2 changed the payment screen, which could break or rename the `order_completed` event. Compare analytics orders with backend orders for Android.
- **Definition changes**: Not applicable. None reported.
- **Partial week**: Checked in data. Both are full Mon–Sun weeks.
- **Seasonality or holidays**: Checked in data. No holidays; desktop and iOS rates are flat week over week.

### 3. Decomposition
| Segment | Prior | Current | Change | Contribution to total change (%) |
|---|---|---|---|---|
| Desktop web | 35.0% (7,000/20,000) | 35.0% (6,825/19,500) | 0.0 pts | 23.1% |
| Mobile web | 25.0% (7,500/30,000) | 25.0% (8,250/33,000) | 0.0 pts | −24.8% |
| iOS app | 40.0% (6,000/15,000) | 40.0% (6,080/15,200) | 0.0 pts | 7.7% |
| Android app | 36.0% (5,400/15,000) | 25.0% (3,825/15,300) | −11.0 pts | 94.0% |
| **Total** | **32.4%** (25,900/80,000) | **30.1%** (24,980/83,000) | **−2.28 pts** | **100%** |

Method: each segment's contribution = (current cart share × current rate) − (prior cart share × prior rate), divided by the total change of −2.28 points. For Android: (18.43% × 25.0%) − (18.75% × 36.0%) = 4.61 − 6.75 = −2.14 points, or 94.0% of −2.28. The desktop and iOS figures are positive contributions to the drop only because their share of carts shrank; mobile web offsets the drop because its share grew.

### 4. Mix vs rate
Most of the move is a rate change. Android's rate fell 11 points, which accounts for −2.03 points (18.43% current share × −11.0 points). The remaining −0.25 points is mix: mobile web, the lowest-converting platform at 25%, grew from 37.5% to 39.8% of carts (30,000 to 33,000), consistent with the influencer campaign.

### 5. Ranked hypotheses
| Hypothesis | Evidence for | Evidence against | Confidence | Next check |
|---|---|---|---|---|
| Android 6.2 payment screen is causing failed or abandoned payments | Only Android's rate moved; drop starts the week 6.2 shipped | Not yet split by app version | High | Android conversion by app version (6.1 vs 6.2) and by day; payment error logs for 6.2 |
| Android 6.2 broke `order_completed` tracking (orders happen but aren't counted) | Same timing; tracking changes often ship with UI redesigns | Unknown until backend comparison | Med | Backend Android order count vs analytics for 8–14 Mar |
| Influencer traffic dilutes the rate | Mobile web carts +10% (3,000) at 25% | Mobile web's own rate is flat | High (small effect) | None needed; it explains −0.25 pts |
| General demand drop | – | Desktop and iOS rates unchanged | Low | – |

### 6. Stakeholder update
Checkout conversion dropped from 32.4% to 30.1% last week. About 94% of the drop is the Android app, where conversion fell from 36% to 25% after version 6.2, with a new payment screen, went out on Tuesday. Other platforms held steady; the influencer campaign added lower-converting mobile web traffic, a small effect. We're now checking whether Android customers are failing to pay or whether tracking broke, by comparing backend orders with analytics. Update by 3pm tomorrow. (76 words)
