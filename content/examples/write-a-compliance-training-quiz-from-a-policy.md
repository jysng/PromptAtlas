## Input: policy_text
Gifts and Hospitality Policy (Tallis Engineering Group), v3
1. Scope: all employees and contractors.
2. Gifts: You may accept gifts with a value of $75 or less per giver per calendar year. Gifts above $75 must be declined or, if declining would cause offence, accepted and handed to Compliance within 5 business days.
3. Cash or cash equivalents (gift cards, vouchers) must never be accepted, regardless of value.
4. Hospitality: Meals and events with a business purpose and the host present are allowed up to $200 per person. Above $200 requires prior written approval from your line manager.
5. During an active tender: no gifts or hospitality of any value may be accepted from a bidder.
6. Public officials: no gifts or hospitality may be offered to a public official without prior written approval from Compliance.
7. Register: all gifts and hospitality above $40 must be logged in the Gifts Register within 10 business days.
8. Concerns: report suspected breaches to Compliance or the confidential Speak Up line.

## Input: learner_audience
Project managers, procurement staff and site engineers in a civil engineering firm; many deal with suppliers and municipal clients

## Input: number_of_questions
6

## Output
### 1. Coverage map

| Policy section | Requirement tested | Question numbers |
|---|---|---|
| 2 | $75 annual limit; hand over within 5 business days | 1 |
| 3 | No cash equivalents | 2 |
| 4 | Hospitality over $200 needs prior manager approval | 3 |
| 5 | Nothing from bidders during a tender | 4 |
| 6 | Public officials need Compliance approval | 5 |
| 7 | Register items above $40 within 10 business days | 6 |

Not covered: §1 (scope) and §8 (reporting route), as they are low-risk. Add a question on §8 if the quiz is used for new starters.

### 2. Quiz
**1.** A supplier gives Amara, a site engineer, a $120 toolkit at year-end. Declining would offend the supplier. What should Amara do?
A) Keep it, since declining would cause offence
B) Accept it and hand it to Compliance within 5 business days
C) Keep it and log it in the Gifts Register
D) Pay the supplier the $45 difference

**2.** A haulage contractor sends Luis, a project manager, a $30 coffee shop gift card to say thanks. Can he keep it?
A) Yes, it is under $75
B) Yes, if he logs it in the register
C) No, gift cards must never be accepted
D) Yes, if his manager approves

**3.** A supplier invites Mei, in procurement, to a dinner with the supplier's team present, costing about $260 per person. What must happen first?
A) Nothing; meals with the host present are always allowed
B) Prior written approval from Mei's line manager
C) Approval from Compliance after the dinner
D) Mei pays the amount above $200 herself

**4.** True or false: During an active tender, Jordan may accept a $15 branded notebook from one of the bidders, because it is under the gift limit.

**5.** Priya wants to take a municipal planning officer to lunch to discuss a permit. What does the policy require?
A) Nothing if the lunch is under $200
B) Line manager approval
C) Prior written approval from Compliance
D) Logging it in the register afterwards

**6.** What is the threshold for logging a gift in the Gifts Register?
A) Any value
B) Above $40
C) Above $75
D) Above $200

### 3. Answer key

| # | Correct | Explanation | Policy section cited |
|---|---|---|---|
| 1 | B | Gifts over $75 must be declined, or accepted and handed over if declining would offend. | §2 "accepted and handed to Compliance within 5 business days" |
| 2 | C | Value does not matter for cash equivalents. | §3 "must never be accepted, regardless of value" |
| 3 | B | $260 is above the $200 limit, so approval is needed beforehand. | §4 "requires prior written approval from your line manager" |
| 4 | False | The tender rule overrides the normal gift limit. | §5 "no gifts or hospitality of any value" |
| 5 | C | Anything offered to a public official needs Compliance approval first. | §6 "without prior written approval from Compliance" |
| 6 | B | The register threshold is lower than the gift limit. | §7 "above $40 must be logged" |

### 4. Pass mark and remediation
**Pass mark: 5 of 6 (83%).** Questions 2, 4 and 5 cover the highest-risk rules, so a miss on any of them should require re-reading even if the learner passes.
- Missed 1 → re-read §2 · Missed 2 → §3 · Missed 3 → §4 · Missed 4 → §5 · Missed 5 → §6 · Missed 6 → §7

**Ambiguity to flag:** §2 says "per giver per calendar year" but does not say whether gifts from several people at the same supplier count together. Ask the policy owner to clarify before adding a cumulative-gift question.

### 5. CSV export
```csv
question,option_a,option_b,option_c,option_d,correct,section
"A supplier gives a site engineer a $120 toolkit; declining would offend. What should they do?","Keep it","Accept and hand to Compliance within 5 business days","Keep it and log it","Pay the $45 difference",B,2
"A contractor sends a $30 gift card. Can the project manager keep it?","Yes, under $75","Yes, if logged","No, never accept gift cards","Yes, with manager approval",C,3
"Supplier dinner at about $260 per person with host present. What must happen first?","Nothing","Prior written line manager approval","Compliance approval afterwards","Pay the excess",B,4
"During an active tender, a $15 notebook from a bidder may be accepted. True or false?","True","False","","",B,5
"Lunch with a municipal planning officer. What is required?","Nothing under $200","Line manager approval","Prior written Compliance approval","Log it afterwards",C,6
"What is the Gifts Register threshold?","Any value","Above $40","Above $75","Above $200",B,7
```

*Training material only; not legal advice.*
