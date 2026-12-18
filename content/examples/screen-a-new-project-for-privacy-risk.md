## Input: project_description
"Smart Coach" for the Pacewell fitness app: an AI feature that reads a user's workout history, sleep and resting heart rate from their wearable, plus their free-text journal notes, and generates a weekly training plan and motivational messages. We want to use a third-party LLM API to generate the plans. Phase 2 idea: let employers who sponsor Pacewell memberships see aggregate engagement dashboards. Launch target is Q2 in the US and EU.

## Input: data_involved
Account data (name, email, date of birth, gender), wearable data (heart rate, sleep, steps, GPS routes) synced via the phone's health platform, journal notes (free text, users sometimes mention injuries, mood, pregnancy), plan feedback ratings. Stored in our cloud database (US region). LLM vendor: not yet chosen. Retention: not decided.

## Input: applicable_frameworks
GDPR, CCPA/CPRA, Washington My Health My Data Act, internal AI use policy

## Output
### 1. Screening result
**Full assessment recommended.** The feature sends health-related data and free-text journal notes to an unselected third-party AI vendor to profile users and generate plans, for EU and US users. Phase 2 adds employer-facing reporting, which raises further risk.
*Not legal advice; High-risk items require privacy counsel review.*

### 2. Data inventory

| Data category | Sensitive? | Source | Purpose | Shared with | Retention |
|---|---|---|---|---|---|
| Name, email | N | User sign-up | Account | Unknown (LLM?) | Unknown |
| Date of birth, gender | N (may reveal minors) | User sign-up | Unknown for this feature | Unknown | Unknown |
| Heart rate, sleep | Y (health) | Wearable via phone health platform | Plan generation | LLM vendor | Unknown |
| Steps | Y (health, interpretation) | Wearable | Plan generation | LLM vendor | Unknown |
| GPS routes | Y (precise location) | Wearable | Unclear | Unknown | Unknown |
| Journal notes | Y (injury, mood, pregnancy) | User free text | Plan and messages | LLM vendor | Unknown |
| Feedback ratings | N | In-app | Plan tuning | Unknown | Unknown |
| Engagement data (Phase 2) | N (aggregate) | Derived | Employer dashboards | Employers | Unknown |

### 3. Risk table

| Risk | Where it arises | L | I | Mitigation | Framework reference to check |
|---|---|---|---|---|---|
| Health data processed without valid consent or basis | "reads… sleep and resting heart rate… plus their free-text journal notes" | H | H | Separate opt-in consent for Smart Coach; feature off by default | Check GDPR Art. 9; check MHMDA consent |
| Vendor retains or trains on data | "use a third-party LLM API" | M | H | DPA with no-training and zero-retention terms; vendor security review | Check GDPR Art. 28; internal AI policy |
| EU data transferred to US | "Launch… in the US and EU"; "US region" | H | M | Transfer mechanism or EU hosting | Check GDPR Chapter V |
| Over-collection | GPS routes and date of birth with no stated purpose | M | M | Exclude fields not needed for plans | Check GDPR Art. 5(1)(c) |
| Re-identification by employers | "employers… see aggregate engagement dashboards" | M | H | Minimum group sizes; no individual views; separate assessment | Check CPRA sensitive data limits |
| Harmful AI advice | "generates a weekly training plan" with injury or pregnancy notes | M | H | Guardrails, disclaimers, human-reviewed safety rules | Internal AI use policy |

### 4. Triggers for full assessment
- **Large-scale sensitive data:** yes (health, location).
- **Profiling or automated decisions:** yes (personalized plans).
- **New technology (AI):** yes.
- **Cross-border transfers:** yes (EU to US).
- **Monitoring:** possible, via continuous wearable sync and Phase 2 employer views.
- **Children's data:** unknown; depends on minimum age.

### 5. Questions for the project team
**Lawful basis and notice**
1. Will Smart Coach be a separate opt-in, and how will consent be recorded and withdrawn?
2. What will the in-app notice say about AI use and the vendor?

**Data minimization**
3. Why are GPS routes and date of birth needed for plan generation?
4. Can journal notes be filtered or summarized before leaving our systems?

**Security**
5. Will data sent to the LLM be pseudonymized?

**Vendors and transfers**
6. Which vendors are shortlisted, and do they offer no-training and zero-retention terms?
7. Where will EU users' data be processed?

**Retention and deletion**
8. How long will generated plans, prompts and journal notes be kept?

**Individual rights**
9. Can users see, export and delete their plans and journal data, including vendor copies?
10. What is the minimum user age?

### 6. Next steps
1. Open a full DPIA before vendor selection: **Privacy program manager**.
2. Answer the 10 questions above: **Product manager**.
3. Run vendor security and privacy due diligence: **Security and procurement**.
4. Review consent design and Washington MHMDA obligations: **Privacy counsel**.
5. Scope Phase 2 employer dashboards as a separate assessment: **Product manager and privacy counsel**.
