## Input: discharge_instructions
Dx: CHF exacerbation. Pt admitted for SOB and LE edema, diuresed w/ IV furosemide.
Meds:
- Furosemide 40 mg PO BID (increased from 40 mg daily)
- Metoprolol succinate 25 mg PO daily - continue
- Lisinopril 10 mg PO daily - continue
- Potassium chloride 20 mEq PO daily - NEW
- STOP ibuprofen
Activity: as tolerated, walk 10-15 min 2-3x/day. No heavy lifting >10 lbs x 1 wk.
Diet: 2 g Na diet. Fluid restriction 1.5 L/day.
Weigh daily same time each AM after voiding. Record in log.
F/u: PCP in 7 days. Cardiology in 2 wks. BMP in 3-5 days.
Call MD if wt gain >2 lbs in 1 day or 5 lbs in 1 wk, worsening swelling, dizziness.
Call 911 for CP, severe SOB, fainting.

## Input: patient_context
Older adult living alone, daughter visits twice a week and helps with medicines. Wears reading glasses. English is first language. Has a bathroom scale.

## Input: reading_level
6th grade

## Output
### Why you were in the hospital
Your heart failure got worse. Extra fluid built up and caused trouble breathing and leg swelling. You got a medicine through an IV to remove the fluid.

### Your medicines

| Medicine | What it is for | How much and when | Status |
|---|---|---|---|
| Furosemide | [Ask your care team] | 40 mg by mouth, 2 times a day | **Changed** (was once a day) |
| Metoprolol succinate | [Ask your care team] | 25 mg by mouth, once a day | Same |
| Lisinopril | [Ask your care team] | 10 mg by mouth, once a day | Same |
| Potassium chloride | [Ask your care team] | 20 mEq by mouth, once a day | **New** |
| Ibuprofen | | Do not take | **Stop** |

### Caring for yourself at home
1. **Weigh yourself every morning.** Do it at the same time, after you use the bathroom. Write the number in your log.
2. **Walk a little each day.** Walk 10 to 15 minutes, 2 or 3 times a day. Do as much as feels OK.
3. **Do not lift more than 10 pounds for 1 week.** A full gallon of milk weighs about 8 pounds.
4. **Eat less salt.** Keep salt (sodium) to 2 grams a day. [Ask your care team for a list of foods to limit.]
5. **Drink less fluid.** Keep all drinks to 1.5 liters a day. That is about 6 cups.

### Follow-up appointments and tests
- [ ] See your main doctor in 7 days.
- [ ] See your heart doctor in 2 weeks.
- [ ] Get a blood test in 3 to 5 days. [Ask your care team where to go.]

### Call your care team if…
- Your weight goes up more than 2 pounds in 1 day.
- Your weight goes up more than 5 pounds in 1 week.
- Your swelling gets worse.
- You feel dizzy.

### Call 911 if…
- You have chest pain.
- You have very bad trouble breathing.
- You faint.

---

### Clinician review list (for staff, not for the patient)

| Issue | Original text | Why it needs review |
|---|---|---|
| Medicine purposes not stated | Meds list | Purpose column left as "[Ask your care team]". Patient and daughter would benefit from a stated reason for each |
| Furosemide timing | "40 mg PO BID" | No times given. Patient lives alone; confirm whether second dose should be early afternoon |
| BMP location and ordering | "BMP in 3-5 days" | No site or order details. Rewritten as "blood test", purpose not stated |
| Low-salt guidance | "2 g Na diet" | No food guidance in original. Consider attaching a standard handout |
| Fluid conversion | "1.5 L/day" | "About 6 cups" added as a unit conversion (1.5 L ≈ 6.3 cups). Confirm acceptable |
| Lifting example | ">10 lbs x 1 wk" | Milk jug example added for clarity, no change to the limit. Confirm acceptable |
| Who to call | "Call MD" | No name or phone number listed. Add the care team contact |
| Large print | Context: reading glasses | Consider printing this in large type |
