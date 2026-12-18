## Input: screen_description
"Add a new payee" flow in the Fernbank mobile banking app (UK). The user is about to send money to someone for the first time, often while the other person is waiting. After they enter details, the app checks the name against the account holder's name at the receiving bank (Confirmation of Payee). A mismatch warning appears if the name doesn't match.

## Input: ui_copy
1. Screen title: Add Payee
2. Field label: Payee Name
3. Field label: Sort code
4. Field label: Account No.
5. Field label: Reference (optional)
6. Button: Submit
7. Inline error (sort code): Invalid input
8. Error banner: Error: account details could not be validated. Please try again later.
9. Toast: Beneficiary added successfully!
10. Modal title: Name doesn't match. Proceed?
11. Modal body: The name you entered does not match the name held on the account. If you continue the money may go to the wrong account and we may not be able to get it back.
12. Modal button: OK
13. Modal button: Cancel
14. Empty state (payee list): You have no saved payees. Click here to add one.

## Input: voice_guidelines
Calm and plain, never alarming. Talk to the customer as "you" and the bank as "we". Sentence case everywhere. Avoid banking jargon where a plain word works. Errors must say what to do next.

## Output
### 1. Summary
- **Three words for the same person:** "Payee", "Beneficiary" and (implied) "account". "Recipient" is plainer and matches the voice guidelines' "avoid jargon" rule.
- **Errors don't say how to fix things.** "Invalid input" and "Please try again later" leave the user stuck, often while someone is waiting for money.
- **The mismatch modal's buttons are risky.** "OK" and "Cancel" don't say which one sends the money to a possibly wrong account. This is the most important fix in the flow.

### 2. Line-by-line table

| # | Element | Current copy | Issue (or "OK") | Suggested rewrite | Character change |
|---|---|---|---|---|---|
| 1 | Screen title | Add Payee | Title case; jargon | Add recipient | +4 |
| 2 | Field label | Payee Name | Title case; jargon. Must match the bank account name | Full name on their account | +16 (longer: tells users which name the check uses) |
| 3 | Field label | Sort code | OK | — | 0 |
| 4 | Field label | Account No. | Abbreviation is read awkwardly by screen readers | Account number | +3 (longer for accessibility) |
| 5 | Field label | Reference (optional) | OK | — | 0 |
| 6 | Button | Submit | Doesn't say what happens | Save recipient | +8 |
| 7 | Inline error | Invalid input | Doesn't say what's wrong or how to fix it | Enter a 6-digit sort code, like 12-34-56 | +27 (longer: an error must give a next step) |
| 8 | Error banner | Error: account details could not be validated. Please try again later. | Passive, vague timing, "Error:" is redundant | We couldn't check these details with the bank. Try again in a few minutes. | +4 |
| 9 | Toast | Beneficiary added successfully! | Third term for the same person; exclamation mark doesn't fit a calm voice | Recipient saved | −16 |
| 10 | Modal title | Name doesn't match. Proceed? | "Proceed?" pushes toward continuing | Name doesn't match | −10 |
| 11 | Modal body | The name you entered does not match the name held on the account. If you continue the money may go to the wrong account and we may not be able to get it back. | Clear and honest; missing comma; "held on" is formal | The name doesn't match the name on this account. If you continue, your money could go to the wrong person and we may not be able to get it back. | −14 |
| 12 | Modal button | OK | Doesn't say it sends money to an unconfirmed account | Continue anyway | +13 |
| 13 | Modal button | Cancel | Unclear whether it cancels the whole flow | Edit details | +6 |
| 14 | Empty state | You have no saved payees. Click here to add one. | "Click here" is a vague link and wrong on mobile; jargon | No saved recipients yet. Add one to pay them faster next time. | +14 |

### 3. Terminology list

| Concept | Terms currently used | Recommended term |
|---|---|---|
| Person receiving money | Payee, Beneficiary | Recipient |
| The receiving bank account | account, account details | Their account (in body copy); Account number (as a label) |
| Saving a new recipient | Submit, added | Save |

### 4. Missing copy
- **Loading (name check):** "Checking the name with their bank…"
- **Success (name matches):** "Name matches: Priya Shah" (shown before saving)
- **Close match:** "This account is in the name of P Shah. Update the name?" with buttons "Use P Shah" and "Keep what I entered"
- **Account number format error:** "Enter an 8-digit account number"
- **Duplicate recipient:** "You've already saved this account as Priya Shah." with button "Pay Priya Shah"
- **Empty state button:** "Add recipient"

### 5. Questions for the team
1. "Confirmation of Payee" is a regulated scheme name. Does legal require "payee" anywhere in this flow? If so, keep it only in the help link, not the UI.
2. Should "Continue anyway" need a second confirmation, or a reason (for example "It's a business account")?
3. Is the toast shown on the payee list or the payment screen? If it's the payment screen, "Recipient saved. Now enter an amount." would guide the next step.
4. Does the modal body need to name the person the user typed, so they can spot their own typo?
