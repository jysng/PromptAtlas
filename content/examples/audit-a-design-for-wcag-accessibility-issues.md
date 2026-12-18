## Input: design_description
Sign-up screen, step 1 of 3, for Greenplate (meal-kit subscription). Page background is light grey with a white card in the middle.

Top: auto-advancing carousel of 3 customer quotes over food photos, changes every 4 seconds, no controls. Quote text is white, 18px regular, directly on the photo.
H1 "Create your account", 24px bold.
Two fields, Email and Password. No visible labels: the placeholder text ("Email", "Password") is the label. Inputs are 48px tall with a 1px light grey border. Password field has an eye icon (20×20px tap area) to show/hide.
Password rules ("8+ characters, 1 number") appear in 12px grey text only after a failed submit.
Error state: field border turns red and the word "Invalid" appears under the field in 12px red.
Checkbox "Send me recipes and offers", 16×16px; the label text is also clickable.
Primary button "Continue", full width, 48px tall, 16px semibold white text.
Below the card: "Already have an account? Log in" with "Log in" as a teal 14px link.
Focus state: browser outline removed to match the brand, no replacement style.

## Input: platform
Responsive web, designed mobile first (375px), also used on desktop

## Input: brand_colors
- #333333: body text and H1
- #FFFFFF: card background, button text
- #F7F9FA: page background
- #2BA39B: primary button background, "Log in" link text
- #9AA0A6: placeholder text and helper text
- #D9DEE2: input borders
- #E5484D: error border and error text

## Output
### 1. Summary
**11 issues: 1 Critical, 7 Serious, 2 Moderate, 1 Minor.**

Top 3 risks:
1. **No visible focus**: keyboard users can't tell where they are on the form at all.
2. **Placeholders used as labels**: the field name disappears as soon as someone types, and the grey fails contrast.
3. **Low contrast on the brand teal**: both the primary button and the "Log in" link fall short of 4.5:1.

### 2. Issue table

| # | Element | Issue | WCAG criterion | Severity | Fix |
|---|---|---|---|---|---|
| 1 | All interactive elements | Focus outline removed with no replacement | 2.4.7 Focus Visible | Critical | Add a 2px #1F7A74 outline with 2px offset on focus for inputs, button, link, checkbox and eye icon |
| 2 | Email and Password fields | Placeholder is the only label; it vanishes on input | 3.3.2 Labels or Instructions | Serious | Add persistent 14px labels above each field in #333333 |
| 3 | Placeholder and helper text | #9AA0A6 on white is 2.64:1 | 1.4.3 Contrast (Minimum) | Serious | Use #6B7177 (4.94:1) |
| 4 | Field error state | Error shown by red border and the vague word "Invalid" | 1.4.1 Use of Color; 3.3.1 Error Identification; 3.3.3 Error Suggestion | Serious | Add an error icon and specific text, e.g. "Enter an email like name@example.com" |
| 5 | Error text | #E5484D on white is 3.91:1 at 12px | 1.4.3 Contrast (Minimum) | Serious | Use #C93A3F (5.05:1) and 14px |
| 6 | "Continue" button | White on #2BA39B is 3.08:1; 16px semibold is not large text | 1.4.3 Contrast (Minimum) | Serious | Darken the button to #1F7A74 (5.13:1) |
| 7 | "Log in" link | #2BA39B on #F7F9FA is 2.92:1 | 1.4.3 Contrast (Minimum) | Serious | Use #1F7A74 (4.86:1) and underline the link |
| 8 | Quote carousel | Auto-advances every 4 seconds with no pause control | 2.2.2 Pause, Stop, Hide | Serious | Stop auto-advance, or add a visible pause button and stop on hover and focus |
| 9 | Input borders | #D9DEE2 on white is 1.36:1 | 1.4.11 Non-text Contrast | Moderate | Use #8A9096 (3.23:1) |
| 10 | Show/hide password icon | 20×20px target | 2.5.8 Target Size (Minimum) | Moderate | Make the tap area at least 24×24px (44×44px recommended on mobile) |
| 11 | Password rules | Requirements shown only after a failed submit | 3.3.2 Labels or Instructions | Minor | Show the rules under the field from the start |

### 3. Contrast check

| Foreground | Background | Ratio | Required | Pass/Fail |
|---|---|---|---|---|
| #333333 text | #FFFFFF | 12.63:1 | 4.5:1 | Pass |
| #FFFFFF button text | #2BA39B | 3.08:1 | 4.5:1 | Fail |
| #2BA39B link | #F7F9FA | 2.92:1 | 4.5:1 | Fail |
| #9AA0A6 placeholder/helper | #FFFFFF | 2.64:1 | 4.5:1 | Fail |
| #E5484D error text | #FFFFFF | 3.91:1 | 4.5:1 | Fail |
| #D9DEE2 input border | #FFFFFF | 1.36:1 | 3:1 | Fail |
| #FFFFFF quote text | Food photo | Not calculable | 3:1 (18px) | Manual check |

All proposed replacements (#1F7A74, #6B7177, #C93A3F, #8A9096) keep the same hue family as the brand palette.

### 4. Annotations for handoff
- [ ] Focus order: carousel pause button → Email → Password → show/hide → checkbox → Continue → Log in.
- [ ] Labels use `<label for>`; don't rely on `placeholder` or `aria-label` alone.
- [ ] Show/hide is a `<button>` with `aria-pressed` and the name "Show password".
- [ ] Error text is linked to its field with `aria-describedby`; set `aria-invalid="true"` on error.
- [ ] On failed submit, move focus to the first field with an error.
- [ ] Password rules are linked to the field with `aria-describedby` from page load.
- [ ] Carousel images are decorative (`alt=""`); quotes are real text, not part of the image.
- [ ] Page title: "Create your account – step 1 of 3 – Greenplate".
- [ ] Email field uses `autocomplete="email"`, password uses `autocomplete="new-password"`.

### 5. Manual checks
- **1.4.3** White quote text over photos: test each photo, or add a dark overlay.
- **1.4.10 Reflow** and **1.4.4 Resize Text**: check at 320px width and 200% zoom.
- **1.4.12 Text Spacing**: confirm labels and errors don't clip.
- **3.3.8 Accessible Authentication (Minimum)**: confirm password managers and paste work.
- **4.1.3 Status Messages**: confirm screen readers announce errors after submit.
- Test the full flow with VoiceOver (iOS) and NVDA (Windows).
