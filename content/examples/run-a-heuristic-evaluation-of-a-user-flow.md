## Input: flow_description
Return an item flow, Wardrobe & Co online clothing store.

Step 1, Orders page: list of orders with date, total and "View" link. No return option on this page.
Step 2, Order detail: items with images. A small grey "Need help?" link at the bottom opens a menu: "Track", "Contact us", "Returns & refunds".
Step 3, Returns & refunds: shows a page of return policy text (about 600 words) with a "Start return" button at the bottom.
Step 4, Select items: checkboxes for each item. Items past the 30-day window are shown normally but the checkbox does nothing when tapped. Dropdown "Reason" with options: "Other", "Defective", "Not as described", "Changed mind", "Size". Selecting "Defective" makes a required photo upload appear below the fold.
Step 5, Refund method: radio buttons "Original payment" and "Store credit (+10%)". Store credit is pre-selected.
Step 6, Return method: "Drop-off" or "Courier pickup (£3.95)". Courier fee is not shown again later.
Step 7, Confirm: button "Submit". After tapping, the screen shows a spinner for 4–6 seconds with no text, then the home page loads. A confirmation email arrives with the QR code for drop-off.

## Input: user_goal
Return one item from a recent order and get the money back to their card

## Input: platform
Responsive web, mostly used on mobile phones

## Output
### 1. Overall verdict
A first-time user can complete the return, but finding it and confirming it are both harder than they should be. The flow hides the entry point, quietly defaults to store credit when this user wants a card refund, and ends without confirming that anything happened. The middle steps (item selection and return method) are mostly sound.

### 2. Issue log

| # | Step / screen | Issue | Heuristic violated | Severity | Recommended fix |
|---|---|---|---|---|---|
| 1 | 7. Confirm | After "Submit", a silent spinner leads to the home page with no confirmation, return number or next step | Visibility of system status | 4 | Show a confirmation screen: return number, refund amount and method, drop-off QR code, and "We've emailed this to you" |
| 2 | 5. Refund method | Store credit is pre-selected; a user who skims will get credit instead of a card refund | Error prevention | 3 | Pre-select nothing and require a choice, or pre-select "Original payment" |
| 3 | 1–2. Orders / order detail | Returns are only reachable through a small grey "Need help?" link | Recognition rather than recall | 3 | Add a "Return items" button on each eligible order in the Orders list and on the order detail page |
| 4 | 4. Select items | Ineligible items look selectable but the checkbox does nothing, with no explanation | Visibility of system status | 3 | Grey out ineligible items with the text "Return window ended on 12 March" |
| 5 | 4. Select items | Required photo upload for "Defective" appears below the fold, so users may tap Next and hit an error they can't see | Error prevention | 3 | Show the upload directly under the dropdown and scroll it into view when it appears |
| 6 | 6–7. Return method / confirm | Courier fee of £3.95 is not shown on the confirm step | Visibility of system status | 2 | Show a summary on the confirm step: item, refund method, return method, fee and the final refund amount |
| 7 | 3. Returns & refunds | A 600-word policy sits between the user and the "Start return" button | Aesthetic and minimalist design | 2 | Put "Start return" at the top; collapse the policy into 3 key points with a "Full policy" link |
| 8 | 4. Select items | "Other" is first in the reason list and "Size" is last; reasons aren't ordered by likelihood | Match between system and real world | 2 | Order by frequency from returns data, with "Other" last |
| 9 | 7. Confirm | "Submit" doesn't say what happens | Consistency and standards | 1 | Label the button "Confirm return" |

### 3. What works well
- Item-level checkboxes make returning one item from a multi-item order straightforward.
- Requiring a photo only for "Defective" keeps the flow short for the most common reasons.
- Showing the courier fee next to the option (step 6) is honest, even if it should be repeated later.
- The confirmation email with a QR code is the right final artefact for drop-off.

### 4. Top 3 fixes
1. **Add a confirmation screen (issue 1).**
   *Before:* spinner, then the home page; the user isn't sure the return went through and may submit it twice.
   *After:* "Return started. Refund of £34.00 to your card ending 4821 once we receive the item." with the QR code and return number on screen.
2. **Remove the store credit default (issue 2).**
   *Before:* store credit is pre-selected, so a fast tapper gets credit they didn't want.
   *After:* both options unselected, "Choose how you'd like your refund" shown above them. Keep the +10% label so the incentive is still visible.
3. **Put "Return items" on the order (issue 3).**
   *Before:* Order → View → scroll → "Need help?" → menu → policy page → button.
   *After:* Orders → "Return items" on the order, which cuts the path from seven actions to two.

### 5. Validate with users
- **Issue 2:** check how many users currently end up with store credit without meaning to, using refund-method data and a 5-person test of step 5.
- **Issue 7:** some users may want to read the policy first. A quick test can show whether the collapsed version raises questions.
- **Spinner duration (issue 1):** confirm whether the 4–6 second wait comes from the courier booking call; if so, a progress message may be needed even with a confirmation screen.
- Possible accessibility concerns for a separate audit: the grey "Need help?" link contrast, and whether screen readers announce the photo upload when it appears.
