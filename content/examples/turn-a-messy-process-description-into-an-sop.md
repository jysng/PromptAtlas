## Input: process_description
Transcript from Carla (accounts payable), recorded for the new starter:
"So invoices come in to the AP inbox, mostly PDFs, sometimes people forward them from their own email which is annoying. First thing, check there's a PO number on it. If there's no PO we send it back to the supplier, well, actually sometimes we chase the budget holder first if it's a supplier we use a lot. Then you key it into Xero, match it to the PO. Oh and before that check it's not a duplicate, we paid one twice last year, search by invoice number and amount. If the amount is more than 10% off the PO, it needs the budget holder to approve the difference, we email them. Anything over £5k also needs Jonas (finance manager) to approve in Xero, regardless. Payment runs are Tuesdays and Fridays, Jonas releases them. Bank detail changes, always call the supplier on the number we have on file, never the one on the email. Then file the PDF in the SharePoint folder for the month. Credit notes, I just apply them to the next invoice, I think that's right."

## Input: process_users
Accounts payable assistants (do the processing), budget holders (approve variances), finance manager (approves high-value invoices and releases payment runs), suppliers

## Input: tools_and_systems
AP shared inbox (Outlook), Xero, SharePoint "AP invoices" folder by month, supplier master list in Xero

## Output
### Purpose and scope
This SOP describes how accounts payable checks, records, approves and files supplier invoices so that only valid invoices are paid, once, to the right account. Out of scope: raising purchase orders, supplier onboarding and expense claims.

### Trigger and outcome
**Trigger:** a supplier invoice arrives in the AP shared inbox.
**Outcome:** the invoice is matched and approved in Xero, scheduled for the next payment run, and the PDF is filed in SharePoint.

### Roles

| Role | Responsibilities in this process |
|---|---|
| AP assistant | Checks, enters and matches invoices; chases missing information; files PDFs |
| Budget holder | Approves variances over 10% against the PO; supplies missing PO numbers |
| Finance manager | Approves invoices over £5,000; releases payment runs |
| Supplier | Sends invoices with a PO number; confirms bank detail changes |

### Procedure
1. **AP assistant** – Open the next invoice in the AP shared inbox (Outlook).
2. **AP assistant** – Check the invoice shows a PO number. If yes → go to step 5; otherwise → step 3.
3. **AP assistant** – If a frequent supplier, email the budget holder for the PO → step 5 when received; otherwise → step 4 (open question 1).
4. **AP assistant** – Return the invoice to the supplier asking for a PO number. Stop here until it's resent.
5. **AP assistant** – Search Xero by invoice number and amount. If a duplicate exists → stop and tell the finance manager (assumption); otherwise → step 6.
6. **AP assistant** – If the invoice requests new bank details → follow the bank detail exception below before continuing.
7. **AP assistant** – Enter the invoice in Xero and match it to the PO.
8. **AP assistant** – Compare invoice amount to the PO. If more than 10% different → step 9; otherwise → step 10.
9. **Budget holder** – Approve or reject the difference by email; AP assistant saves the email to the invoice in Xero (assumption).
10. **AP assistant** – If the invoice is over £5,000 → step 11; otherwise → step 12.
11. **Finance manager** – Approve the invoice in Xero.
12. **AP assistant** – File the PDF in the SharePoint "AP invoices" folder for the current month.
13. **Finance manager** – Release approved invoices in the Tuesday or Friday payment run (Xero).

### Exceptions and escalation

| Situation | What to do | Escalate to |
|---|---|---|
| Invoice forwarded from a staff member's personal inbox | Process it, and ask the staff member to have the supplier send future invoices to the AP inbox | — |
| Supplier asks to change bank details | Call the supplier on the number in the Xero supplier master list, never the number on the email. Update only after they confirm | Finance manager |
| Budget holder doesn't reply about a variance | [Placeholder: chase timing not described] | Finance manager (assumption) |
| Credit note received | Apply it to the supplier's next invoice in Xero (process owner to confirm) | Finance manager |

### Controls and quality checks
- **Duplicates:** search on both invoice number and amount before entry (step 5). A duplicate was paid last year.
- **Bank detail fraud:** never act on bank details sent by email without a call-back to the number on file.
- **Approval thresholds:** finance manager checks in each payment run that every invoice over £5,000 shows their approval.
- **Variances:** an invoice more than 10% off its PO can't enter a payment run without the budget holder's approval attached.

### Metrics
- Average days from invoice received to scheduled for payment.
- Number of invoices returned for missing PO, per month.
- Duplicate or incorrect payments found, per quarter (target: zero).

### Open questions
1. When should we chase the budget holder instead of returning the invoice? Who counts as a "frequent supplier"?
2. How long do we wait for a budget holder to approve a variance before escalating?
3. Is applying credit notes to the next invoice the agreed policy? Carla wasn't sure.
4. Should variance approvals be recorded in Xero rather than by email?
5. What's the cut-off for an invoice to make the Tuesday or Friday run?

### Improvement ideas
1. Run the duplicate check (step 5) before the PO check, so no time is spent chasing PO numbers for invoices already paid.
2. Record variance approvals in Xero instead of email, so the audit trail sits with the invoice.
3. Publish the AP inbox address on POs to cut forwarded invoices.
