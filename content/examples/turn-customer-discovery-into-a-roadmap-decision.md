## Input: product_context
Rosterly, shift scheduling software for care homes and home-care agencies (20–200 care staff). Managers build rotas, staff swap shifts in a mobile app. 340 customers.

## Input: research_question
What makes filling last-minute shift gaps hard for care managers, and is it a problem worth solving next quarter?

## Input: target_segment
Registered managers and rota coordinators at care homes or home-care agencies who fill at least 3 short-notice gaps a week

## Input: interview_notes
P1 (care home, 60 staff): "Every morning starts with someone calling in sick." Texts staff one by one from her personal phone. "Last Tuesday I sent 14 texts before anyone said yes."
P2 (home-care agency, 120 staff): uses a WhatsApp group. Problem: two people say yes, or nobody does. "Then I'm covering the visit myself."
P3 (care home, 45 staff): calls agency staff when bank staff say no. Agency costs about double. "Agency is the expensive answer to a slow process."
P4 (home-care agency, 80 staff): biggest issue is knowing who's qualified, e.g. who can do medication or hoist visits. "I can't just send anyone."
P5 (care home, 30 staff): fills gaps fine; small team, everyone knows each other. Bigger issue for her is holiday planning.
P6 (home-care agency, 150 staff): WhatsApp group plus a spreadsheet of who's available. "Half my day is chasing replies." Also worried about overtime rules.
P7 (care home, 90 staff): uses agency for most gaps, would rather use own staff. "If I could ask all my bank staff at once, with the right skills, I'd use agency half as much."

## Output
*Step 3 recommended "Help managers fill a short-notice gap with qualified staff without messaging people one by one" (RICE 96, strong evidence), with qualification filtering as runner-up because it is better built as part of the same feature than alone.*

### Proposal
We will build an "open shift broadcast" that sends a gap to every available, qualified staff member at once and fills it with the first person to accept. We expect managers to fill short-notice gaps faster and use expensive agency staff less.

### Why this, why now
- **5 of 7 managers** (P1, P2, P3, P6, P7) fill gaps by texting, calling or WhatsApp-ing staff, or by turning to agency staff when that's too slow.
- **3 of 7** described the process as slow (P1, P3, P6): "Half my day is chasing replies" (P6), "Last Tuesday I sent 14 texts before anyone said yes" (P1).
- **2 of 7** linked the slow process to agency spend, which costs them about double (P3, P7). This is a weak signal on cost; we have no spend figures yet.

### What we are not doing
- **Standalone qualification tracking:** real (P4), but most valuable as a filter inside the broadcast, so we'll include basic skill tags there.
- **Holiday planning:** raised by 1 manager (P5) who doesn't struggle with gaps; weak signal.
- **Overtime rule checks:** raised by 1 manager (P6); revisit after broadcast launches.

### Plan
1. **Validation test (3 weeks):** concierge test with 5 customers. Managers text us a gap; we broadcast it via SMS to their qualified staff manually. *Go if* median time to fill is under 30 minutes for at least 3 of 5 customers.
2. **Build v1 (6 weeks) (assumption: 2 engineers):** broadcast from the rota, first-to-accept, skill tags, push notifications. *Go to wider release if* 20 pilot customers use it for at least half their gaps.
3. **Release to all customers (2 weeks):** in-app announcement and help article.

### Success metrics
- **Primary:** median time to fill a short-notice gap drops from the manager-reported baseline to under 30 minutes for active users, within 60 days of release (assumption: baseline measured in the concierge test).
- **Guardrail:** staff notification opt-out rate stays under 5%.

### Risks
- **Staff ignore broadcasts.** Mitigation: limit to available, qualified staff and cap at 3 broadcasts per person per day.
- **Two people accept at once.** Mitigation: lock the shift on first acceptance and notify others immediately.
- **Skill data is missing or out of date.** Mitigation: let managers send without filtering; prompt them to add skills when they do.

### Decision needed
Approve a 3-week concierge test starting in January and provisionally reserve 2 engineers for 6 weeks in Q1, released only if the test meets its go criterion.
