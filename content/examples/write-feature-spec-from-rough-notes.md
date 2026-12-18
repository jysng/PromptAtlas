## Input: product_context
Hearthly, a home-services marketplace app where homeowners book vetted cleaners, handymen and gardeners. 85,000 monthly active homeowners, 6,200 active pros. Web and mobile.

## Input: rough_notes
From #product-ideas thread and last Tuesday's call:
- Mei (ops): "We refund around 300 bookings a month because the pro couldn't get in." Lockbox codes and gate codes go in the free-text "notes" field, which pros say they don't always see.
- Daniel (PM): want a proper "access instructions" section per home. Codes, parking, pets, alarm.
- Ana (eng): storing door codes in plain text is a no-go. Encrypt at rest, show to the pro only on the day of the job? Or 2 hours before?
- Mei: pros also complain about pets, "nobody told me about the dog".
- Daniel: reuse saved instructions for repeat bookings automatically.
- Someone asked about smart lock integration, Daniel: "not now".
- Legal (Femi): need consent wording if we store alarm codes. Unsure about liability if a code leaks.
- Data: 22% of bookings are repeat bookings at the same home.
- Disagreement: Ana thinks codes should disappear from pro's view after the job ends. Daniel wants pros to keep access for recurring jobs.

## Output
### Summary
We're adding a structured "access instructions" section to each home so pros reliably see entry codes, parking, pet and alarm details before a job. Around 300 bookings a month are refunded because the pro couldn't get in, and the current free-text notes field isn't working.

### Problem
Homeowners put entry details in the general "notes" field, which pros "don't always see". The result is failed visits: ops refunds "around 300 bookings a month because the pro couldn't get in". Pros also report surprises on arrival: "nobody told me about the dog". There's no structured place for this information and nothing carries over between bookings, even though 22% of bookings are repeats at the same home.

### Goals and non-goals
**Goals**
- Pros see access details for every job before they arrive.
- Sensitive codes are stored and shown securely.
- Homeowners enter details once per home, not per booking.

**Non-goals**
- Smart lock integration ("not now").
- Changing the general booking notes field.
- Verifying that codes entered by homeowners are correct.

### User stories
1. **As a homeowner, I want to save access instructions for my home so that I don't retype them for every booking.**
   - Fields: entry code, parking, pets, alarm, other.
   - Saved instructions are attached to new bookings at that home automatically.
2. **As a pro, I want to see access instructions in the job details so that I can get in without calling the homeowner.**
   - Instructions appear in a dedicated section above general notes.
   - Codes are shown only within the agreed time window before the job.
3. **As a homeowner, I want to know my codes are protected so that I'm comfortable sharing them.**
   - Codes are masked in the homeowner's own view until tapped.
   - Consent wording is shown before saving an alarm code.
4. **As a pro, I want to know about pets before I arrive so that I can prepare or decline.**
   - Pet details appear on the job offer, before the pro accepts.

### Scope

| Item | In v1? | Reason |
|---|---|---|
| Structured access fields per home | Yes | Core fix for failed entries |
| Encrypted storage of codes | Yes | Eng requirement ("plain text is a no-go") |
| Auto-attach to repeat bookings | Yes | 22% of bookings are repeats |
| Pet info on job offer | Yes | Direct pro complaint |
| Pro access after job ends for recurring jobs | Later | Unresolved disagreement; see open questions |
| Smart lock integration | No | Ruled out for now |

### Success metrics
- **Primary:** refunds due to "pro couldn't get in" fall from ~300 to under 150 a month within 60 days of launch (assumption: target).
- **Guardrail:** booking completion rate doesn't drop.
- **Guardrail:** zero code exposures outside the agreed time window.

### Risks and dependencies
- **A code leak causes a break-in claim.** Owner: Legal. Mitigation: consent wording, liability review before launch.
- **Homeowners don't fill in the new fields.** Owner: Design. Mitigation: prompt for instructions during the first booking at a home.
- **Encryption adds delay to job details loading.** Owner: Eng. Mitigation: load codes separately, only when the time window opens.

### Open questions
1. When do codes become visible to the pro: day of the job, or 2 hours before? (Eng, Design)
2. Should codes disappear after the job ends, or stay visible for recurring jobs? (Leadership)
3. What consent wording is needed for alarm codes, and what is our liability if a code leaks? (Legal)
4. How many of the ~300 monthly refunds involved codes that were in the notes field versus missing entirely? (Data)

Biggest unknown: whether the liability for storing alarm and door codes is acceptable to the business.
