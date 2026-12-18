## Input: legacy_code
# pricing/discounts.py  (last meaningful change: 2019)
_cache = {}

def apply_discounts(order, codes, user=None):
    total = 0
    for item in order['items']:
        total += item['price'] * item.get('qty', 1)
    if total == 0:
        return -1
    applied = []
    for c in codes:
        c = c.strip().upper()
        if c in _cache:
            d = _cache[c]
        else:
            d = db.get_discount(c)
            _cache[c] = d
        if d is None:
            continue
        if d['type'] == 'pct':
            total = total - total * d['value'] / 100
        elif d['type'] == 'fixed':
            total = total - d['value']
        if d.get('single_use'):
            db.mark_used(c, user['id'])
        applied.append(c)
        if d.get('exclusive'):
            break
    if total < 0:
        total = 0
    order['total'] = round(total, 2)
    order['applied_codes'] = applied
    try:
        analytics.track('discount_applied', {'codes': applied, 'total': total})
    except:
        pass
    return order['total']

## Input: planned_change
Product wants percentage discounts applied before fixed-amount discounts, whatever order the customer enters the codes in, and the total discount capped at 50% of the pre-discount total.

## Output
### 1. In one paragraph
`apply_discounts` takes an order dict and a list of codes the customer typed, works out the item total, applies each valid code in the order entered, writes `total` and `applied_codes` back onto the order, sends an analytics event and returns the final total. It is probably called from both cart preview and checkout (callers not shown), which matters because it also marks single-use codes as used.

### 2. Walkthrough

| Section | What it does | Side effects | Notes or surprises |
|---|---|---|---|
| `_cache = {}` | Module-level cache of discount lookups | Shared across all requests in the process | Never cleared; also caches `None` |
| Item loop | Sums `price * qty`, defaulting qty to 1 | None | Floats, not `Decimal` |
| `if total == 0: return -1` | Empty or free order exits early | None | Returns `-1` and leaves `order['total']` unset |
| Code loop | Normalises, looks up, applies each code to a running total | DB read; `db.mark_used` write | Order of codes changes the result |
| `exclusive` check | Stops after an exclusive code | None | Codes entered *before* it still apply |
| Clamp and write-back | Floors at 0, rounds, mutates `order` | Mutates caller's dict | `round()` on floats |
| Analytics | Tracks codes and unrounded total | Network call | Bare `except:` hides all errors |

### 3. Implicit contracts
- Callers must treat `-1` as "nothing to discount", not as a price.
- `user` must be passed whenever a single-use code is possible; `user=None` raises `TypeError` at `user['id']`.
- Every item has a numeric `price`; a missing key raises `KeyError`.
- Discount records always have `type` of `'pct'` or `'fixed'`; any other type is silently treated as a valid code that changes nothing but is still added to `applied`.

### 4. Danger zones
1. **Order dependence.** `total = total - total * d['value'] / 100` uses the running total. Your change alters results for every multi-code order; detect with tests 1 and 2 below.
2. **Single-use marking during calculation.** `db.mark_used(c, user['id'])` runs even if the order is never placed. If you re-run the loop (sort, then cap), you could mark a code twice. Detect by asserting `mark_used` call counts.
3. **Stale cache.** `_cache[c] = d` keeps expired or deleted codes valid, and newly created codes invalid, until restart.
4. **Exclusive semantics.** `break` after an exclusive code means sorting codes changes *which* codes get applied, not just their order.
5. **Silent analytics failure.** `except: pass` will also hide bugs you introduce inside the `try`.

### 5. Dead or suspicious code
- Unknown discount types are applied as no-ops but recorded in `applied_codes`: verify before removing.
- Duplicate codes are applied twice (`["TEN", "TEN"]` gives 81.0 on 100): verify whether anything relies on this before removing.
- Analytics gets the unrounded total, not `order['total']`.

### 6. For your planned change
**Affected lines:** the whole `for c in codes` loop and the `if total < 0` clamp. Keep the `-1` early return, the write-back keys, the call signature and single-use marking exactly once per applied code.

**Characterization tests to write first** (items totalling 100.00; `TEN` = 10% pct, `FIVE` = 5 fixed, `EXCL20` = 20% pct exclusive):
1. `test_pct_then_fixed`: codes `["TEN", "FIVE"]` → `85.0`
2. `test_fixed_then_pct`: codes `["FIVE", "TEN"]` → `85.5` (this is the result your change will deliberately alter to `85.0`)
3. `test_empty_order_returns_minus_one`: items `[]` → `-1`, `'total' not in order`
4. `test_duplicate_code_stacks`: `["TEN", "TEN"]` → `81.0`
5. `test_exclusive_after_other_code`: `["TEN", "EXCL20", "FIVE"]` → `72.0`, `applied_codes == ["TEN", "EXCL20"]`
6. `test_single_use_marked_once`: one single-use code, `user={'id': 7}` → `mark_used` called once with `(code, 7)`

### 7. Questions to ask the team
1. Is `apply_discounts` called on cart preview as well as checkout? If so, single-use codes are being consumed on preview today.
2. With the new ordering, should an exclusive code still block codes entered before it?
3. Does the 50% cap apply before or after the floor at zero, and should capped codes still appear in `applied_codes`?
