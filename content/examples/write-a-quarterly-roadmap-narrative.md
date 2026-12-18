## Input: company_goals
1. Grow net revenue retention from 104% to 110% by end of 2027.
2. Cut new-customer time to first value from 21 days to 7 days.
3. Pass SOC 2 Type II audit by June 2027 (required by 3 enterprise deals in pipeline).

## Input: planned_initiatives
- Guided setup: replace the 40-page setup doc with an in-app checklist and templates. M. Support says 60% of onboarding tickets are "how do I configure X".
- Usage-based add-on for API calls: new pricing tier for heavy API users. M. 18 accounts exceeded the soft API limit last quarter.
- Audit logs: exportable admin audit log. M. Required for SOC 2 and asked for in all 3 enterprise deals.
- SSO enforcement and SCIM: L. Required for SOC 2 controls.
- Dashboard redesign: S. Design team wants to refresh the look.
- Slack alerts for overdue approvals: S. Top-voted idea on the feedback board (212 votes).

## Input: deprioritized_items
Mobile app (requested by some field teams), Salesforce integration v2, AI-generated approval summaries

## Input: quarter
Q2 2027

## Output
### Headline
In Q2 we will clear the security work blocking enterprise deals, get new customers to value in their first week, and start charging fairly for heavy API use.

### Where we are
Net revenue retention is 104% against a 110% goal for the end of 2027. New customers take 21 days to reach first value, and 60% of onboarding support tickets are configuration questions. Three enterprise deals in the pipeline depend on us passing a SOC 2 Type II audit by June. Last quarter, 18 accounts exceeded the soft API limit with no way for us to charge for that usage.

### Theme 1: Earn enterprise trust
SOC 2 has a fixed June deadline and three named deals depend on it, so this work goes first. Both initiatives are audit controls; audit logs were also requested directly in all three deals.

| Initiative | Goal it serves | Expected outcome | Size | Confidence |
|---|---|---|---|---|
| Audit logs | 3. SOC 2 | Admins can export a full audit trail; control evidence ready for auditors | M | High |
| SSO enforcement and SCIM | 3. SOC 2 | Identity controls meet SOC 2 requirements; enterprise IT can manage access centrally | L | Med |

### Theme 2: Value in the first week
Customers who take three weeks to set up are slower to expand and easier to lose. With most onboarding tickets about configuration, replacing the setup document with guided, in-product steps is the most direct way to shorten the path.

| Initiative | Goal it serves | Expected outcome | Size | Confidence |
|---|---|---|---|---|
| Guided setup | 2. Time to value | New customers configure the product without reading the setup doc; configuration tickets fall | M | Med |
| Slack alerts for overdue approvals | 1. NRR (assumption: faster approvals increase active use) | Approvals stop stalling; more teams use the product weekly | S | Low |

### Theme 3: Grow revenue from existing customers
Heavy API users are getting more value than they pay for. A usage-based add-on turns that into expansion revenue and gives us a fair answer when accounts exceed limits.

| Initiative | Goal it serves | Expected outcome | Size | Confidence |
|---|---|---|---|---|
| Usage-based API add-on | 1. NRR | Accounts over the limit upgrade to a paid tier instead of being throttled or ignored | M | Med |

**Dashboard redesign: Unclear link to goals.** The input describes it as a visual refresh. We'll hold it unless the design team can tie it to time to value or retention.

### What we are not doing
- **Mobile app:** requested by some field teams, but no evidence it moves retention or onboarding. Revisit if field-team accounts show higher churn or name mobile in renewal conversations.
- **Salesforce integration v2:** doesn't serve a Q2 goal. Revisit if it appears as a requirement in enterprise deals.
- **AI-generated approval summaries:** no link to the three goals yet. Revisit once Slack alerts show whether approval speed affects usage.

### How we will know it worked
- SOC 2 Type II audit passed by 30 June 2027.
- Median time to first value for Q2 sign-ups: 14 days, on the way to 7 (proposed).
- Configuration-related onboarding tickets down from 60% to 35% of onboarding tickets (proposed).
- At least 6 of the 18 over-limit accounts on the API add-on by end of quarter (proposed).
- Net revenue retention: 106% at end of Q2 (proposed).

### Risks and dependencies
- **SSO and SCIM is the largest item and on the audit's critical path.** Mitigation: start it in week 1 and agree the minimum controls with the auditor early.
- **Security work could crowd out guided setup.** Mitigation: separate teams for Theme 1 and Theme 2, with no shared engineers.
- **API pricing may upset existing heavy users.** Mitigation: give current over-limit accounts 60 days' notice and an introductory rate.
- **Guided setup depends on templates from customer success.** Mitigation: CS commits to 5 templates by week 4.

### Asks
1. **Decision:** approve the API add-on pricing and notice period by 15 April (Finance and Sales leadership).
2. **Support:** customer success to provide setup templates and review the checklist.
3. **Decision:** confirm the dashboard redesign is on hold unless tied to a goal (Head of Design).
