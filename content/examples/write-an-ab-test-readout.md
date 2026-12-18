## Input: experiment_design
Test: "Annual toggle default" on the Brushstroke pricing page.
Hypothesis: defaulting the billing toggle to Annual (showing the lower monthly-equivalent price) will increase paid conversion.
Control: toggle defaults to Monthly. Variant: toggle defaults to Annual.
Unit: visitor (cookie), 50/50 split. Planned: 24,000 visitors per arm, 28 days, 1–28 Feb 2027.
Primary metric: paid conversion within 14 days of first pricing page view.
Guardrails (pre-registered): refund rate among converters within 14 days must not rise by more than 1 percentage point; 14-day revenue per visitor (net of refunds) must not fall.
Pre-registered segment: none.

## Input: results_data
Control: 24,180 visitors, 1,209 conversions, 48 refunds. Revenue per visitor £4.10 (SD £21.50).
Variant: 24,050 visitors, 1,347 conversions, 81 refunds. Revenue per visitor £5.02 (SD £24.80).
Device cut: Mobile control 12,900 / 610 conv; mobile variant 12,820 / 640. Desktop control 11,280 / 599; desktop variant 11,230 / 707.
No tracking changes during the test. Ran the full 28 days.

## Input: decision_owner
Mei Tanaka, Head of Growth, and the pricing working group

## Output
### TL;DR
- **Result:** defaulting to Annual raised paid conversion from 5.00% to 5.60% (+12.0% relative, 95% CI +0.20 to +1.00 points), and revenue per visitor rose 22%.
- **But** the refund rate among converters rose from 3.97% to 6.01%, breaking the pre-registered guardrail of +1 point.
- **Recommendation: Iterate.** Confident the conversion gain is real; not confident it's worth the refund rise as designed.

### Validity checks
| Check | Result | Pass/Fail/Unknown |
|---|---|---|
| Sample ratio mismatch | 24,180 vs 24,050; χ² = 0.35, p = 0.55 | Pass |
| Planned vs actual runtime | 28 of 28 days; both arms above 24,000 | Pass |
| Novelty effect | No daily data provided | Unknown |
| Tracking or metric changes | None reported | Pass |

χ² = Σ (observed − expected)² ÷ expected, expected = 48,230 ÷ 2 = 24,115 per arm: 2 × 65² ÷ 24,115 = 0.35.

### Primary metric: 14-day paid conversion
| Variant | n | Value | Abs. lift | Rel. lift | 95% CI | p-value |
|---|---|---|---|---|---|---|
| Control (Monthly) | 24,180 | 5.00% (1,209) | – | – | – | – |
| Variant (Annual) | 24,050 | 5.60% (1,347) | +0.60 pts | +12.0% | +0.20 to +1.00 pts | 0.003 |

Two-proportion z-test. CI: (p₂ − p₁) ± 1.96 × √(p₁(1−p₁)/n₁ + p₂(1−p₂)/n₂) = 0.60 ± 1.96 × 0.204 points. z uses the pooled rate (5.30%): z = 2.94.

### Guardrails
| Metric | Control | Variant | Abs. change | Rel. change | 95% CI | p-value |
|---|---|---|---|---|---|---|
| Refund rate (of converters) | 3.97% (48/1,209) | 6.01% (81/1,347) | **+2.04 pts** | +51% | +0.36 to +3.72 pts | 0.018 |
| Revenue per visitor (net) | £4.10 | £5.02 | +£0.92 | +22.4% | +£0.51 to +£1.33 | < 0.001 |

Refunds: two-proportion z-test as above. Revenue: Welch's t-test, SE = √(21.50²/24,180 + 24.80²/24,050) = £0.21; t = 4.35.

**Flag:** the refund rise is significant and exceeds the +1 point limit. The CI's lower end (+0.36) is under 1 point, so the true rise could be within limits, but the best estimate is twice the limit.

### Segments (exploratory, not for decision)
- **Desktop:** 5.31% → 6.30% (+0.99 pts, CI +0.37 to +1.60).
- **Mobile:** 4.73% → 4.99% (+0.26 pts, CI −0.26 to +0.79), inconclusive.
- These cuts weren't pre-registered, and with two comparisons one could look different by chance. Treat the desktop/mobile gap as a lead, not a finding.

### Recommendation: Iterate
The hypothesis held: an Annual default lifts conversion, and net revenue per visitor rose even after refunds. But refunds rose by about half, which suggests some customers bought annual without realising, a cost to trust and support load that revenue numbers don't capture. Shipping now would break a guardrail the group agreed in advance. We recommend keeping the Annual default but making the billed-today amount unmissable, then re-testing with the same guardrails.

### Follow-ups
1. **Designer:** variant B showing the full amount billed today (e.g. "£[annual price] billed today") beside the Annual price; run a 2-week test against current control.
2. **Analyst:** read refund reasons for the 81 variant refunds to confirm accidental annual purchases.
3. **Analyst:** pull daily conversion by arm to rule out a novelty effect.
