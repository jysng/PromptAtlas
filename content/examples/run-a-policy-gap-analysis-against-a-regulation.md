## Input: regulation_text
(Illustrative excerpt of a state data breach notification rule)
§4(a) A covered business that discovers a breach of security affecting personal information of residents shall notify affected residents without unreasonable delay and no later than 30 days after discovery.
§4(b) Notice shall include: a description of the incident, the categories of information involved, the date or estimated date range of the breach, contact information for the business, and the toll-free numbers of the major consumer reporting agencies.
§4(c) If more than 500 residents are affected, the business shall also notify the State Attorney General within the same period.
§5 A third-party service provider that maintains personal information on behalf of a covered business shall notify the business within 10 days of discovering a breach.
§6 A covered business shall maintain records of each breach determination, including determinations that notice was not required, for 3 years.
§7 A covered business shall implement and maintain reasonable security procedures, including an incident response plan that is tested at least annually.

## Input: internal_policy
Halverson Mutual Credit Union — Information Security Incident Policy v2.1
2.1 All suspected security incidents must be reported to the IT Service Desk immediately.
2.3 The CISO will classify incidents as Low, Medium or High within 48 hours.
3.1 For High incidents involving member data, Compliance will notify affected members as soon as practicable.
3.2 Member notices will describe what happened and what members can do to protect themselves.
4.1 Vendor contracts should require vendors to report security incidents promptly.
5.1 Incident tickets are retained for 1 year.
6.1 The Incident Response Plan is maintained by the CISO and reviewed every 2 years.

## Input: organization_context
Halverson Mutual Credit Union, 210 staff, ~68,000 members, operating in one US state. Uses a core banking vendor and a card processor that hold member personal information.

## Output
### Scope note
Analyzed §4(a)–(c), §5, §6 and §7 of the excerpt provided. All appear to apply: the credit union holds residents' personal information and uses third-party providers. §5 places the duty on vendors, but the credit union needs contract and process controls to receive those notices. Federal financial regulator requirements were not supplied and are out of scope.
*Not legal advice; confirm applicability and High-severity gaps with counsel.*

### Obligation map

| # | Regulation ref | Obligation (short quote) | Policy reference and quoted text | Coverage | Gap description |
|---|---|---|---|---|---|
| 1 | §4(a) | "no later than 30 days after discovery" | 3.1 "as soon as practicable" | Partial | No 30-day outer limit; notice limited to "High" incidents |
| 2 | §4(b) | Notice content: description, categories, date range, contact, CRA numbers | 3.2 "what happened and what members can do" | Partial | Missing categories, date range, contact details and CRA toll-free numbers |
| 3 | §4(c) | Notify Attorney General if more than 500 residents | No matching policy text | None | No regulator notification step |
| 4 | §5 | Vendor to notify within 10 days | 4.1 "should require vendors to report… promptly" | Partial | "Should" and "promptly" do not secure a 10-day duty (interpretation) |
| 5 | §6 | Keep breach determination records 3 years, including "notice not required" | 5.1 "retained for 1 year" | Partial | Retention too short; determinations not documented as records |
| 6 | §7 | Incident response plan "tested at least annually" | 6.1 "reviewed every 2 years" | Partial | Review is not testing; frequency too low |

### Gap register

| Gap | Severity | Remediation action | Suggested owner | Evidence needed |
|---|---|---|---|---|
| 1. No 30-day deadline; tied to "High" class | High: risk of late notice and penalty | Add 30-day deadline from discovery for any breach of personal information, regardless of internal class | Compliance Officer | Notification log with discovery and notice dates |
| 2. Incomplete notice content | Medium: defective notices may need reissuing | Adopt a notice template with all §4(b) elements | Compliance Officer | Approved template |
| 3. No Attorney General notice | High: missed regulator notice | Add step for incidents affecting more than 500 residents | General Counsel | Procedure and AG submission records |
| 4. Weak vendor terms | High: late vendor notice delays the 30-day clock | Require 10-day (or shorter) breach notice in core banking and card processor contracts | Vendor Management Lead | Executed contract amendments |
| 5. 1-year retention | Medium: cannot evidence past decisions | Retain breach determination records, including "no notice" decisions, for 3 years | CISO | Records schedule and sample files |
| 6. Plan not tested annually | Medium: plan may fail in practice | Annual tabletop exercise with after-action report | CISO | Exercise report and attendance |

### Policy language suggestions
**3.1 (replace):** "If Compliance determines that a breach of security has affected residents' personal information, Compliance must notify affected individuals without unreasonable delay and no later than 30 days after discovery, regardless of the incident's internal classification. If more than 500 residents are affected, General Counsel must notify the State Attorney General within the same period."

**4.1 (replace):** "Vendor contracts must require the vendor to notify Halverson Mutual of any breach of security involving member personal information within 10 days of discovery, or sooner where the contract allows."

**6.1 (replace):** "The CISO must test the Incident Response Plan at least annually through a tabletop or live exercise and record findings and remediation actions."

### Open questions for counsel
1. §4(a) "after discovery": does discovery start when the Service Desk receives the report (2.1) or when the CISO classifies it (2.3)? The policy allows 48 hours for classification.
2. §4(c): is the 500 threshold counted per incident or in total across related incidents?
3. §5: the duty sits with the vendor. Do existing contracts need amending, or can notice terms be added at renewal?
4. Does any federal financial regulator rule impose a shorter notice period that should override these timelines?

*Note: updated policy wording is not evidence of a working control. Collect the operational evidence listed in the gap register.*
