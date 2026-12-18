## Input: component_name
Segmented control

## Input: component_notes
Used to switch between 2–5 views of the same content, e.g. "Day / Week / Month" on the calendar and "List / Board" on projects. Teams currently use tabs or radio buttons for this and it looks different everywhere.
Decisions from the review on 2 Dec:
- Single select only. No multi-select (use filter chips for that).
- Max 5 segments. Over 5, use a dropdown.
- Segments are equal width by default.
- Icon-only segments allowed but must have a tooltip and accessible name.
- Selected segment has a raised "pill" background that slides between segments.
Undecided: what happens on narrow screens when labels don't fit; whether a segment can be disabled individually.
Sizes explored: small (32px tall) for toolbars, medium (40px) default.

## Input: design_tokens
color.surface.subtle (#F2F4F7), color.surface.default (#FFFFFF), color.text.primary (#1D2433), color.text.secondary (#5B6475), color.text.disabled (#A3AAB8), color.border.default (#D0D5DD), color.focus.ring (#2E6BE6)
space.2 (4px), space.3 (8px), space.4 (12px), space.5 (16px)
radius.md (6px), radius.lg (8px)
type.label.sm (13px/16px, 500), type.label.md (14px/20px, 500)
elevation.1 (0 1px 2px rgba(16,24,40,0.08))
motion.duration.fast (120ms), motion.easing.standard

## Input: platforms
React (web app), must work with mouse, touch and keyboard. Desktop and tablet widths; mobile web is secondary.

## Output
### 1. Overview
A segmented control switches between 2–5 views of the same content, with exactly one view selected at a time. It replaces the mix of tabs and radio buttons currently used for view switching.

**Use when**
- Switching the layout or time range of content already on the page (Day / Week / Month).
- Options are mutually exclusive and there are 2–5 of them.
- The change applies immediately, without a Save step.

**Don't use when**
- Options navigate to different content or pages → use **Tabs**.
- More than one option can be active → use **Filter chips**.
- There are more than 5 options, or the choice is part of a form that is submitted → use **Dropdown** or **Radio group**.

### 2. Anatomy
1. **Track**: container behind all segments (required).
2. **Segment**: one clickable option (required, 2–5).
3. **Label**: text inside a segment (required unless the segment is icon-only).
4. **Icon**: leading icon in a segment (optional).
5. **Selection pill**: raised background behind the selected segment (required).
6. **Tooltip**: shown on icon-only segments (required for icon-only, otherwise not used).

### 3. Variants and sizes

| Variant | Purpose | Token differences |
|---|---|---|
| Medium (default) | Page-level view switching | Height 40px (Needs token); label type.label.md; segment padding space.4 horizontal; track radius radius.lg; pill radius radius.md |
| Small | Toolbars and dense headers | Height 32px (Needs token); label type.label.sm; segment padding space.3 horizontal; track and pill radius radius.md |
| Icon-only | Compact toggles (List / Board) | Same as its size; segment is square; icon size Needs token |

### 4. States

| State | Visual change | Tokens |
|---|---|---|
| Default (unselected) | Text on track background, no border | color.surface.subtle, color.text.secondary |
| Hover (unselected) | Text darkens | color.text.primary |
| Selected | Pill appears behind segment | color.surface.default, elevation.1, color.text.primary |
| Focus (keyboard) | 2px ring around the focused segment, 2px offset | color.focus.ring |
| Active (pressed) | No extra change beyond selected | — |
| Disabled (whole control) | All text greyed, no hover, pill stays on selected | color.text.disabled |
| Disabled segment (proposed) | That segment's text greyed and skipped by arrow keys | color.text.disabled |

### 5. Behavior
- Selecting a segment applies immediately and fires `onChange`. No confirmation.
- One segment is always selected; there's no empty state. The consumer sets the initial value.
- Segments are equal width, set by the widest label.
- **Overflow (proposed):** if the control doesn't fit its container, labels truncate with an ellipsis at a minimum segment width; below 360px container width, switch to the Dropdown component with the same options. Show the full label in a tooltip when truncated.
- **Motion:** the pill slides to the new segment over motion.duration.fast with motion.easing.standard. With `prefers-reduced-motion`, the pill moves without animation.
- The track has a 4px inner padding (space.2) between its edge and the pill.

### 6. Accessibility
**Role:** `role="radiogroup"` on the track with an accessible name; each segment is `role="radio"` with `aria-checked`. (Use tabs semantics only if the consumer uses this to swap content panels, which the guidelines discourage.)

| Key | Action |
|---|---|
| Tab | Moves focus into the control (to the selected segment) and then out |
| Left / Up arrow | Selects the previous segment, wrapping to the last |
| Right / Down arrow | Selects the next segment, wrapping to the first |
| Home / End | Selects the first / last segment |
| Space | Selects the focused segment if not already selected |

- **Accessible name:** the group needs a visible label or `aria-label` ("Calendar view"). Icon-only segments need `aria-label` matching their tooltip.
- **Focus:** roving tabindex; only the selected segment is in the tab order.
- **Target size:** at least 24×24px; the small size meets this at 32px tall.
- **Contrast:** color.text.secondary on color.surface.subtle must meet 4.5:1, and the focus ring must meet 3:1 against both surfaces. Verify both in the token review.

### 7. Content guidelines
- Labels: 1–2 words, max 12 characters. Sentence case.
- Use nouns for views, not verbs.
- All labels in one control should be the same type (all time ranges, all layouts).

| Do | Don't |
|---|---|
| Day / Week / Month | Daily view / Show week / Month |
| List / Board | View as list / Kanban board view |

### 8. Props / API suggestion

| Prop | Type | Default | Notes |
|---|---|---|---|
| `options` | `{ value: string; label: string; icon?: IconName; disabled?: boolean }[]` | — | Required. 2–5 items; warn in dev if more |
| `value` | `string` | — | Required. Controlled |
| `onChange` | `(value: string) => void` | — | Required |
| `size` | `"md" \| "sm"` | `"md"` | |
| `iconOnly` | `boolean` | `false` | Requires `label` for tooltip and `aria-label` |
| `disabled` | `boolean` | `false` | Disables the whole control |
| `aria-label` | `string` | — | Required if there's no visible label |
| `fullWidth` | `boolean` | `false` | Stretches track to container |

### 9. Open decisions
1. Approve individually disabled segments (proposed above) or remove `options[].disabled`.
2. Confirm the overflow rule: truncate, then switch to Dropdown below 360px.
3. Add tokens for control heights (32px, 40px) and icon size.
4. Confirm color.text.secondary on color.surface.subtle meets 4.5:1.
