## Input: component_name
Inline alert

## Input: existing_variants
1. Billing page "payment failed" box: red background, white text, no icon, no dismiss.
2. Settings "changes saved" message: green bar at top of form, disappears after 3 seconds.
3. Dashboard "trial ends in 5 days": yellow box with a "Upgrade" button and an X to dismiss; comes back on every page load.
4. Import screen warnings: orange text with a warning emoji, no container.
5. Reports "data is delayed" notice: blue box with an info icon, link "Learn more".
6. Team page errors: red border box with icon, used for form submission errors, lists each field error.

## Input: design_tokens
color.feedback.info.bg (#EAF2FF), color.feedback.info.border (#3B73D9), color.feedback.success.bg (#E8F6EE), color.feedback.success.border (#1E8A4C), color.feedback.warning.bg (#FFF5E0), color.feedback.warning.border (#B26B00), color.feedback.error.bg (#FDECEC), color.feedback.error.border (#C8302C), color.text.primary (#1B2230), space.3 (8px), space.4 (12px), space.5 (16px), radius.md (6px), type.body.md (14px/20px), type.label.md (14px/20px, 600)

## Input: platforms
React web app (desktop and tablet)

## Output
*The audit reduced six instances to four tone variants (info, success, warning, error) with optional title, action and dismiss. The accessibility review required an icon and text label for every tone, so color is never the only signal, and ruled out alerts that disappear on their own.*

An inline alert shows a short, important message in the context of the page or section it relates to, and stays until the issue is resolved or the user dismisses it.

### When to use
- A problem or status affects the section the user is looking at (a failed payment on the billing page).
- The user needs to act, or should know something before they continue.
- A form submission failed and you need to list what to fix.

### When not to use
- Confirming a completed action, like "Changes saved" → use **Toast**.
- Interrupting the user to make a decision → use **Dialog**.
- Promotions or account-wide announcements → use **Page banner**.
- Help text for a single field → use the field's **error or helper text**.

### Variants
**Info.** Neutral context that helps the user understand what they see. Example: "Report data is up to 2 hours behind today."

**Success.** A positive status that persists on the page, not a passing confirmation. Example: "Your domain is verified. Emails now send from yourcompany.com."

**Warning.** Something needs attention soon but isn't broken yet. Example: "Your trial ends in 5 days. Add a payment method to keep your reports."

**Error.** Something failed and the user must act. Example: "We couldn't charge your card ending 4821. Update your payment details to avoid losing access."

Each variant can include a title, one action (button or link) and a dismiss button. Errors can't be dismissed until resolved.

### Content guidelines
- Title: optional, up to 6 words. Body: up to 2 sentences.
- Sentence case. End body text with a period, titles without one.
- Say what happened and what to do next, in that order.

| Do | Don't |
|---|---|
| "We couldn't import 12 rows. Download the error file to fix them." | "Import error!" |
| "Update payment details" (button) | "Click here" |
| "Your trial ends in 5 days." | "Heads up! Don't miss out!" |

### Accessibility
- Every alert has an icon and the tone is announced to screen readers ("Error:", "Warning:"), so color is never the only signal.
- Errors and warnings that appear after a user action are announced automatically. Alerts present on page load aren't, so place them at the top of their section.
- Don't put the only route to fix a problem inside a dismissible alert.
- Alerts don't disappear on a timer. If a message only needs to show briefly, use a toast.
- Keep actions to one button or link, and name it with the action ("Update payment details").

### Migration notes

| Current instance | Replace with | What changes |
|---|---|---|
| 1. Billing "payment failed" (red box, white text) | Error, with "Update payment details" action | Light red background with dark text; adds icon; not dismissible |
| 2. Settings "changes saved" (green bar, 3 seconds) | **Toast**, not inline alert | Moves to a toast |
| 3. Dashboard trial reminder (yellow, reappears) | Warning, with "Upgrade" action and dismiss | Dismissal is remembered for 24 hours (proposed); the upgrade link stays in the account menu |
| 4. Import warnings (orange text, emoji) | Warning | Gets a container and icon; emoji removed |
| 5. Reports "data is delayed" (blue box) | Info, with "Learn more" link | Visual tokens only |
| 6. Team page form errors | Error, with title and field list | Each listed error links to its field |

Replace instances 1 and 6 first: they carry the highest-risk messages.

### Changelog
**1.0:** Inline alert released with info, success, warning and error variants, replacing six one-off message styles.
