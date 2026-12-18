## Input: failing_examples
Reviewer flags from last week's listing batch (12 of 340 listings flagged):
F1. Spec: "Sideboard, oak veneer on MDF, 160 x 45 x 80 cm". Output bullet: "Crafted from solid oak". Note: wrong material.
F2. Output title: "Brava Velvet Accent Chair with Gold Metal Legs, Deep Seat, Ideal for Living Room, Bedroom or Reading Nook" (105 chars). Note: title over 80 chars.
F3. Spec: "Rug 120 x 170 cm". Output: "Measures 52 x 67 in". Note: conversion wrong.
F4. Spec: "Indoor use only". Output: "Perfect for patios and balconies". Note: contradicts spec.
F5. Output title 88 chars. Note: too long.
F6. Spec: "60% cotton, 40% polyester". Output: "100% pure cotton". Note: wrong material.
F7. Spec: "Diameter 450 mm". Output: "45 inches across". Note: unit wrong.
F8. Output: "Eco-friendly and sustainably made". Note: not in spec.
F9. Output title 84 chars. Note: too long.
F10. Spec partly in Italian ("Lampada da tavolo, ottone"). Output bullets half in Italian. Note: should be English.
F11. Spec: "Set of 2 mugs". Output: "Set of 2". Expected: "Set of 4". Note: count wrong.
F12. Output: "Handmade by artisans". Note: spec says machine-made.

## Input: system_setup
Claude Haiku 4.5, temperature 0.7. System prompt: "You are a copywriter for Nookery, a homeware marketplace. Write a catchy product title and 5 bullet points that make customers want to buy. Use the supplier spec." No retrieval or tools. Spec sheets are pasted in as raw text from supplier PDFs.

## Input: success_definition
Title max 80 characters. 5 bullets. Every factual claim (material, size, use, count) matches the spec exactly; dimensions shown in cm with inches in brackets. UK English. No claims that aren't in the spec.

## Output
### 1. Per-example notes
| Example ID | What went wrong | Failure category | Likely cause |
|---|---|---|---|
| F1 | Veneer upgraded to solid oak | Material overstated | Prompt ("make customers want to buy") |
| F2 | Title 105 chars | Length violation | Prompt (no limit stated) |
| F3 | 120 x 170 cm given as 52 x 67 in (should be 47 x 67) | Unit conversion error | Model capability |
| F4 | "Indoor only" became "perfect for patios" | Invented claim | Prompt |
| F5 | Title 88 chars | Length violation | Prompt |
| F6 | 60/40 blend became 100% cotton | Material overstated | Prompt |
| F7 | 450 mm read as 45 in | Unit conversion error | Model capability, input format |
| F8 | "Eco-friendly" with no source | Invented claim | Prompt |
| F9 | Title 84 chars | Length violation | Prompt |
| F10 | Bullets half in Italian | Wrong language | Prompt (no language rule), input |
| F11 | Output matches spec; expected answer is wrong | None (label issue) | Bad expected answer |
| F12 | "Handmade" contradicts spec | Invented claim | Prompt |

### 2. Failure taxonomy
11 real failures (F11 excluded as a label issue).

| Category | Definition | Count | % of failures | Representative |
|---|---|---|---|---|
| Length violation | Title over 80 characters | 3 | 27.3% | F2 |
| Invented claim | States a benefit or use not in the spec, or contradicts it | 3 | 27.3% | F4 |
| Material overstated | Upgrades the material to a more premium one | 2 | 18.2% | F1 |
| Unit conversion error | Wrong or missing cm-to-inch conversion | 2 | 18.2% | F3 |
| Other | Output language not English (F10) | 1 | 9.1% | F10 |

With 12 examples, these percentages are unreliable; treat the ranking as a hypothesis to confirm on a larger sample.

### 3. Root cause analysis
- **Length violation**: the prompt never states the 80-character limit. All three failures are 84–105 characters, consistent with the model aiming for "catchy" and keyword-rich.
- **Invented claim**: "make customers want to buy" invites persuasive filler, and temperature 0.7 increases it. F4, F8 and F12 all add selling points; none appear in the spec.
- **Material overstated**: same instruction, more harmful outcome. In F1 and F6 the model "upgraded" materials, which is a trading-standards risk, not just a quality one.
- Unit errors (F3, F7) are a model arithmetic weakness: F7 also misread mm as cm. A prompt fix will help less here.

### 4. Recommended fixes
| Fix | Targets | Expected impact | Effort | Regression risk |
|---|---|---|---|---|
| State the 80-char limit and add a code check that regenerates if exceeded | Length | F2, F5, F9 | S | Low |
| Replace "make customers want to buy" with "only state facts from the spec; never add or upgrade claims" | Invented, Material | F1, F4, F6, F8, F12 | S | Med (copy may get flatter) |
| Lower temperature to 0.2 | Invented, Material | Supports the above | S | Low |
| Convert units in code; pass cm and inches to the model | Unit conversion | F3, F7 | M | Low |
| Add "Write in UK English, translating any non-English spec text" | Other | F10 | S | Low |
| Post-check: flag listings with materials or terms ("solid", "100%", "handmade", "eco") not in the spec | Invented, Material | Safety net | M | Low (needs review queue) |

### 5. Eval additions
- Add all 11 failures to the regression set, plus held-out variants (other veneer, blend and indoor-only products).
- Automated checks: title length ≤ 80 (code); cm values and conversions match the spec (code); banned-unless-in-spec terms list (regex); language detection on bullets (code). Groundedness of other claims: LLM judge against the spec.

### 6. Label issues
- **F11**: the spec says "Set of 2" and the output says "Set of 2"; the expected "Set of 4" is wrong. Fix the label and check who wrote it, in case other labels in that batch came from the wrong spec.
