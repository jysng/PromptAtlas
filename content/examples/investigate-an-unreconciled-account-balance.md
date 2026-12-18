## Input: account_details
GL 1010, Operating bank account (Harbourline Bank, current account), Pellam Marine Supplies Ltd. GL-to-bank reconciliation, period end 30 November 2026. Opening balances agreed at 31 October. GL balance 30 Nov: £84,615.40. Bank statement balance 30 Nov: £81,688.20.

## Input: ledger_transactions
Nov transactions not yet matched to the bank (all other Nov items matched):
- 24 Nov | PAY-7731 | Supplier payment, Corran Ropes | -£1,872.00
- 26 Nov | REC-5520 | Customer receipt, Tidewater Yachts | +£640.00
- 26 Nov | REC-5521 | Customer receipt, Tidewater Yachts | +£640.00
- 28 Nov | CHQ-10482 | Cheque to Benmore Electrical | -£1,250.00
- 30 Nov | DEP-1130 | Counter deposit, cash and cheques | +£3,400.00

## Input: comparison_transactions
Bank statement items not yet matched to the GL:
- 24 Nov | FPS CORRAN ROPES | -£1,827.00
- 26 Nov | FPS TIDEWATER YACHTS | +£640.00
- 30 Nov | ACCOUNT FEE NOV | -£45.00
- 30 Nov | CREDIT INTEREST | +£12.80
- 30 Nov | DD SUBSCRIPTN 88412 | -£150.00
Deposit DEP-1130 appears on the statement dated 1 Dec. Cheque 10482 had not been presented by 4 Dec.

## Input: reconciliation_difference
£2,927.20 (GL higher than bank)

## Output
### 1. Reconciliation summary

| Balance per GL | Balance per bank | Difference | Explained | Unexplained remainder |
|---|---|---|---|---|
| £84,615.40 | £81,688.20 | £2,927.20 | £2,777.20 | £150.00 |

- **Difference:** £84,615.40 − £81,688.20 = £2,927.20.
- **Explained:** £3,400.00 (deposit in transit) − £1,250.00 (outstanding cheque) + £640.00 (duplicate receipt) + £45.00 (bank fee) − £12.80 (interest) − £45.00 (transposition) = £2,777.20.
- **Unexplained:** £2,927.20 − £2,777.20 = £150.00, the direct debit with no GL entry.

**Tests:**
- **Half-difference:** £2,927.20 ÷ 2 = £1,463.60. No single item matches, so a sign error is unlikely.
- **Divisible by 9:** the Corran Ropes difference is £1,872.00 − £1,827.00 = £45.00, and £45.00 ÷ 9 = 5, consistent with transposed digits (72 and 27).

### 2. Unmatched items

| Date | Reference | Amount | Status | Likely cause | Evidence |
|---|---|---|---|---|---|
| 24 Nov | PAY-7731 / FPS CORRAN ROPES | GL −£1,872.00; bank −£1,827.00 | Amount mismatch | Transposition in the GL | Same payee and date; difference £45.00 divisible by 9 |
| 26 Nov | REC-5521 | +£640.00 | In GL only | Duplicate posting of REC-5520 | Same customer, amount and date; only one bank credit |
| 28 Nov | CHQ-10482 | −£1,250.00 | In GL only | Outstanding cheque | Not presented by 4 Dec |
| 30 Nov | DEP-1130 | +£3,400.00 | In GL only | Deposit in transit | Credited on the bank statement 1 Dec |
| 30 Nov | ACCOUNT FEE NOV | −£45.00 | In source only | Bank fee not booked | Statement line |
| 30 Nov | CREDIT INTEREST | +£12.80 | In source only | Interest not booked | Statement line |
| 30 Nov | DD SUBSCRIPTN 88412 | −£150.00 | In source only | Unknown direct debit | Statement line only; no matching invoice in the data |

### 3. Reconciling items
**Timing items (expected to clear)**
- DEP-1130, +£3,400.00: cleared 1 Dec.
- CHQ-10482, −£1,250.00: expected when presented. Follow up with Benmore Electrical if not presented by 31 Dec.

**Errors requiring correction**
- REC-5521: duplicate receipt, £640.00.
- PAY-7731: overstated by £45.00.
- Bank fee of £45.00 and interest of £12.80, not yet booked.

### 4. Proposed adjusting entries

| Debit account | Credit account | Amount | Description | Support needed |
|---|---|---|---|---|
| Trade receivables (Tidewater Yachts) | 1010 Bank | £640.00 | Reverse duplicate receipt REC-5521 | Remittance showing a single £640.00 payment |
| 1010 Bank | Trade payables (Corran Ropes) | £45.00 | Correct PAY-7731 from £1,872.00 to £1,827.00 | Supplier invoice or remittance for £1,827.00 |
| Bank charges | 1010 Bank | £45.00 | November account fee | Bank statement |
| 1010 Bank | Interest income | £12.80 | November credit interest | Bank statement |

After these entries, the GL is £84,615.40 − £640.00 + £45.00 − £45.00 + £12.80 = £83,988.20. The bank, adjusted for timing items, is £81,688.20 + £3,400.00 − £1,250.00 = £83,838.20. The remaining £150.00 is the open item.

### 5. Reconciliation note
I reconciled GL 1010 to the Harbourline Bank statement at 30 November 2026, starting from agreed 31 October balances. The £2,927.20 difference comprises:
- two timing items: a deposit in transit of £3,400.00, cleared 1 Dec, and an outstanding cheque of £1,250.00
- two GL errors: a duplicate receipt of £640.00, and a £45.00 transposition on a supplier payment
- unbooked bank fees of £45.00 and interest of £12.80

Four correcting entries are proposed, each with supporting documents. A £150.00 direct debit (reference SUBSCRIPTN 88412) remains unexplained and is carried as an open item, not adjusted. After the entries, the reconciliation balances except for that item.

### 6. Open items
- **£150.00 direct debit, SUBSCRIPTN 88412.** Ask AP and the budget holders whether anyone set up a new subscription. If no one recognises it, ask Harbourline Bank for the originator details and consider an indemnity claim.
- **CHQ-10482.** Confirm it is presented in December.
