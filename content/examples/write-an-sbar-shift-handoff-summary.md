## Input: shift_notes
Bed 14. POD 1 lap chole, converted to open d/t adhesions. PMH T2DM (metformin held), HTN. Allergy: PCN (rash). Full code.
0700 VS T 37.9, HR 98, BP 132/78, RR 18, SpO2 94% RA. Pain 6/10 incision, PCA hydromorphone, pt using approx 4x/hr.
1100 T 38.1. Provider notified, ordered CBC, lactate, blood cx x2 — drawn 1130, results pending. IS encouraged, pulling 750 mL.
1300 BG 212, sliding scale lispro given per order.
JP drain RUQ: 80 mL serosanguinous this shift.
Foley d/c'd 1000, has not voided yet as of 1800. Bladder scan not done.
Ambulated to chair x1 with 1 assist, steady. Morse 50.
Wife at bedside, asking when she can talk to surgeon. Surgeon said will round "this evening".
Ate clear liquids, tolerated ~400 mL. IV LR 100 mL/hr.
1800 T 38.0, HR 102, BP 128/76, SpO2 93% RA. Pain 5/10.

## Input: unit_type
Adult surgical step-down unit, 12-hour shifts, bedside handoff at 1900

## Input: handoff_priorities
Unit standard: read aloud at bedside; highlight pending results and anything time-sensitive first; patient and family included where appropriate.

## Output
### S – Situation
Bed 14, POD 1 lap chole converted to open (adhesions). Temps up today, 38.0 at 1800; labs and blood cultures pending.

### B – Background
- T2DM (metformin held), HTN.
- PCN allergy (rash). Full code.
- 1100: T 38.1, provider notified; CBC, lactate, blood cx x2 drawn 1130.
- Foley out 1000.

### A – Assessment
- 1800: T 38.0, HR 102, BP 128/76, SpO2 93% RA (0700: HR 98, SpO2 94%).
- Pain 5/10 (was 6/10), hydromorphone PCA ~4x/hr.
- IS 750 mL.
- RUQ JP: 80 mL serosanguinous.
- BG 212 at 1300, sliding scale given.
- Clears ~400 mL; LR 100 mL/hr.
- Not voided since Foley out; no bladder scan.
- Chair x1, 1 assist, steady.

### R – Recommendation / Requests
- [ ] CBC, lactate, blood cx results.
- [ ] Voiding: 8 hrs since Foley out.
- [ ] BG checks, sliding scale per order.
- [ ] Surgeon rounding this evening; wife wants to speak with them.
- [ ] Keep encouraging IS.

### Safety flags
- Falls: Morse 50, 1 assist.
- PCN allergy.
- PCA, JP drain.

---

### Clarify before handoff
1. RR at 1800 is not recorded. What was it?
2. Has the provider been updated on the 1800 temp and HR of 102?
3. Is there an order or unit protocol for a bladder scan after Foley removal, and what time limit applies?
4. PCA use of about 4 times per hour: does that match the lockout settings, and has the pain plan been reviewed?
5. When is the next glucose check due?
6. Any IV access details (site, gauge, last site check)? Not in the notes.
