## Input: account_and_attendees
Marlowe Regional Transit Authority (public bus operator, ~900 buses, 3 depots).
- Keisha Abara, Director of Fleet Maintenance. Downloaded our "Predictive maintenance for bus fleets" guide; booked the call.
- Tomasz Vey, Maintenance Planning Manager. Reports to Keisha. LinkedIn shows 15 years at the authority.
- Unknown: someone from IT may join ("I'll bring someone from IT if they're free").

## Input: deal_context
Inbound. Keisha wrote in the booking form: "Road calls are up this year and we're getting pressure from the board about service reliability." Mentioned they use an in-house maintenance system built ~2012. A public tender may be required above a certain value (not stated). No competitors mentioned.

## Input: our_offering
Gearline: predictive maintenance platform for bus and truck fleets. Reads telematics and fault codes, predicts component failures (brakes, batteries, HVAC, transmissions) 2–4 weeks ahead, and creates work orders in the existing maintenance system via API.

## Input: call_length
30 minutes

## Output
### Find out before the call
- Who from IT is joining, and their role.
- The authority's procurement threshold for a public tender (check their website).
- Which telematics provider the buses use, if public.

### 1. Call goal
Agree on a 60-minute working session with Keisha, Tomasz and IT to review a sample of their fault-code and road-call data.

### 2. Agenda to share at the start
1. **Your situation and the road-call trend** (15 min)
2. **How maintenance planning and decisions work today** (8 min)
3. **Whether a deeper look makes sense, and next steps** (7 min)

*Upfront contract:* "If by the end it's not a fit, it's fine to say so, and if it is, we'll agree on a next step together. Does that work?"

### 3. Hypotheses
- We think **road calls are rising from failures that gave warning signs**, because Keisha linked road calls to reliability pressure and downloaded a predictive maintenance guide.
- We think **planning is mostly mileage or calendar based**, because the in-house system dates from around 2012.
- We think **the board's pressure gives this a deadline**, because Keisha mentioned it unprompted.

### 4. Question bank

| Topic | Question | Why it matters | Follow-up probe |
|---|---|---|---|
| Situation* | "Walk me through what happens when a bus breaks down in service." | Maps the current process and pain | "Where does it get slow or expensive?" |
| Situation | "How are preventive maintenance intervals set today?" | Tests the mileage/calendar hypothesis | "How often do you change them?" |
| Pain* | "Which failures cause the most road calls?" | Matches pain to our components | "Is that the same across all 3 depots?" |
| Pain | "What warning signs, if any, did those buses show beforehand?" | Tests whether failures are predictable | "Does anyone look at fault codes now?" |
| Impact* | "What does a road call cost you, in money or in service?" | Builds the business case | "How does the board measure reliability?" |
| Impact | "What happens if the trend continues for another year?" | Urgency | "Who feels that most?" |
| Process | "How do work orders get created in your system today?" | Integration fit | "Who maintains the system?" |
| Process | "What data do you get from the buses now?" | Telematics readiness | "Who owns that data?" |
| Decision* | "Besides you, who would be involved in choosing a tool like this?" | Buying committee | "What role does the board play?" |
| Decision | "How do purchases like this usually get approved here?" | Tender rules | "Is there a value above which it goes to tender?" |
| Timeline* | "Is there a date by which you need to show the board progress?" | Real deadline | "What would you want to show them?" |
| Budget | "How are improvements like this usually funded?" | Budget path | "Is this year's budget set?" |

*\* = must-ask*

### 5. Attendee notes
- **Keisha (Director):** cares about board pressure and reliability numbers. *Ask:* "What would the board need to see in six months to feel reliability is improving?"
- **Tomasz (Planning Manager):** cares about workload and whether this fits how planning really works. *Ask:* "What would make a prediction useful to your planners rather than more noise?"
- **IT (if present):** cares about integration and data security with a 2012 system. *Ask:* "How do other systems connect to the maintenance system today?"

### 6. Likely objections
- **"Our system is too old to integrate."** "That's worth checking properly. Could we look at how work orders get in today with your IT team?"
- **"We'd have to go to tender."** "Understood. It's helpful to know early. What does the process look like so we can fit it?"
- **"Our techs already know which buses are trouble."** "That knowledge is valuable. Where does it live today, and what happens when people move on?"

### 7. Next-step ask
"Would you be open to a 60-minute session with Tomasz and IT, where we look at three months of your fault-code and road-call data?"
*Fallback:* "Could you share a sample export so I can come back with what we'd likely flag?"

### 8. Post-call checklist
Pain and top failure types · road-call cost and volume · board deadline · buying committee and roles · tender threshold · telematics provider and data owner · current system integration method · next meeting date and attendees.
