## Input: project_brief
From: Helen Marsh (COO)
Subject: Customer portal for order tracking

Our customer service team is drowning in "where's my order" calls, about 2,400 a month, roughly 45% of all inbound calls. Our trade customers want to check order status, download invoices and see delivery slots themselves. I'd like a self-service portal live before the spring building season starts, ideally by end of March. We've talked to two agencies; Northbeam Digital quoted around £85k. IT (Raj) says the ERP has an API but it's "not well documented". We should start with order tracking and invoices; online ordering would be great but probably later. Sales are nervous customers will stop calling their account managers. Can you put a charter together for the exec meeting on the 14th?

## Input: organization_context
Calderstone Supplies, a building materials wholesaler with 9 depots and about 3,800 trade customers (builders, contractors). Customer service team of 14. Small in-house IT team of 4, mostly supporting the ERP.

## Input: constraints
Budget ceiling £100,000 for the year. Go-live target 31 March 2027. No more than 1 IT person can be assigned. Customer data must not leave the UK.

## Output
### Project name and one-line purpose
**Calderstone Trade Portal:** give trade customers self-service access to order status, invoices and delivery slots, cutting "where's my order" calls.

### Background and business case
Customer service handles about 2,400 "where's my order" calls a month, roughly 45% of inbound calls, from 3,800 trade customers who want to check orders and invoices themselves. Spring building season is the busiest period, so a portal live before it begins would relieve the team when volume peaks.

### Objectives
1. Launch a portal with order tracking, invoice download and delivery slot visibility by 31 March 2027.
2. Reduce "where's my order" calls from 2,400 to 1,600 a month (−33%) by 30 June 2027 (assumption: target).
3. Have 1,000 of 3,800 trade customers (26%) log in at least once by 30 June 2027 (assumption: target).
4. Stay within the £100,000 budget.

### Scope

| Item | In scope / Out of scope | Notes |
|---|---|---|
| Order status tracking | In scope | Core need |
| Invoice download | In scope | Requested by customers |
| Delivery slot visibility | In scope | View only |
| Online ordering | Out of scope | "Probably later," per brief |
| Changing or booking delivery slots | Out of scope | View only in v1 |
| Mobile app | Out of scope | Mobile-friendly website only (assumption) |
| Account manager features or CRM changes | Out of scope | Sales concerns handled through communication, not features |

### Deliverables and milestones

| Milestone | Deliverable | Target date | Owner role |
|---|---|---|---|
| Charter approved | Signed charter | 14 Jan 2027 | COO |
| Agency contracted | Signed contract | [TBD – COO] | Project manager |
| ERP API assessed | Integration feasibility report | [TBD – IT lead] | IT lead |
| Pilot with 50 customers | Working portal for pilot group | [TBD – project manager] | Agency |
| Go-live | Portal open to all trade customers | 31 Mar 2027 | Project manager |

### Roles
- **Sponsor: Helen Marsh (COO).** Approves scope, budget and go-live.
- **Project manager: [TBD – COO].** Runs the plan, vendor and reporting.
- **IT lead: Raj.** ERP integration and data access; the one IT person assigned.
- **Agency: Northbeam Digital (if selected).** Design and build.
- **Customer service lead.** Defines what customers need; measures call reduction.
- **Sales director.** Represents account managers; shapes customer communication.

### Budget and resources
- Agency quote: about £85,000 (estimate, one of two quotes).
- Remaining £15,000 for hosting, contingency and pilot support (estimate).
- 1 IT person (Raj), time allocation [TBD – IT lead].

### Top risks and assumptions

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Undocumented ERP API delays integration | High | High | Run a 2-week technical spike before contracting the agency |
| One IT person can't cover integration and ERP support | Medium | High | Agree Raj's project days with the IT manager; agency handles API work where possible |
| Sales resist, fearing fewer customer calls | Medium | Medium | Involve the sales director in launch messaging; show account managers portal activity |
| Agency hosts data outside the UK | Low | High | Make UK hosting a contract requirement |

**Assumptions**
- Customers will use a web portal on their phones on site (assumption).
- The ERP holds accurate delivery slot data (assumption).

### Success criteria and approval
The sponsor will judge the project complete when the portal is live for all trade customers, calls are trending toward the 30 June target, and spend is within £100,000.

| Role | Name | Signature | Date |
|---|---|---|---|
| Sponsor | Helen Marsh | | |
| Project manager | [TBD] | | |

### Decisions needed
1. **Who is the project manager?** COO, by 14 January.
2. **Is 31 March realistic?** With an undocumented API, one IT person and no agency contracted yet, about 11 weeks remain after approval. COO to decide after the API spike, by 31 January, whether to keep the date or narrow scope (for example, order tracking first, invoices in April).
3. **Which agency?** COO, after a second quote is compared, by 21 January.
4. **Confirm the call reduction and adoption targets.** COO and customer service lead, by 14 January.
