## Input: stack_trace
2026-12-03T09:14:22.418Z ERROR checkout-api request_id=7f3a9c21 POST /v1/carts/preview 500 region=CA
Traceback (most recent call last):
  File "/app/api/routes/carts.py", line 58, in preview_cart
    totals = calculate_totals(cart.lines, region=cart.region)
  File "/app/billing/totals.py", line 24, in calculate_totals
    tax += _tax_for(line, rates)
  File "/app/billing/totals.py", line 12, in _tax_for
    return line.unit_price * line.quantity * rates[line.tax_code]
KeyError: 'GIFT_CARD'

## Input: relevant_code
# billing/tax_rates.py
def load_rates(region: str) -> dict[str, Decimal]:
    rows = db.fetch_all(
        "SELECT tax_code, rate FROM tax_rates WHERE region = %s", [region]
    )
    return {r["tax_code"]: r["rate"] for r in rows}

# billing/totals.py
from decimal import Decimal
from billing.tax_rates import load_rates

def _tax_for(line, rates):
    return line.unit_price * line.quantity * rates[line.tax_code]

def calculate_totals(lines, region):
    rates = load_rates(region)
    subtotal = Decimal("0")
    tax = Decimal("0")
    for line in lines:
        subtotal += line.unit_price * line.quantity
        tax += _tax_for(line, rates)
    tax = tax.quantize(Decimal("0.01"))
    return Totals(subtotal=subtotal, tax=tax, total=subtotal + tax)

# migrations/0142_gift_cards.sql (deployed 2 Dec)
INSERT INTO tax_rates (region, tax_code, rate) VALUES ('US', 'GIFT_CARD', 0);

## Input: runtime_context
Python 3.12, FastAPI, Postgres 15. Started 2 Dec after the gift card launch, which added GIFT_CARD SKUs to the catalogue in all regions (US, CA, UK). About 310 errors a day, all on carts containing a gift card, only in CA and UK. US carts with gift cards work. Users see "Something went wrong" at checkout and cannot pay.

## Output
### 1. What failed
`_tax_for` looked up the tax rate for a gift card line in the region's rates dictionary, and there is no `GIFT_CARD` rate for CA or UK, so the lookup raised `KeyError`.

### 2. Ranked hypotheses

| # | Root cause hypothesis | Evidence for | Evidence against | Confidence | How to confirm |
|---|---|---|---|---|---|
| 1 | Migration 0142 seeded `GIFT_CARD` only for US; CA and UK have no row | Migration inserts only `'US'`; errors only in CA and UK; started on deploy day | None | High | `SELECT region FROM tax_rates WHERE tax_code = 'GIFT_CARD';` should return only US |
| 2 | Catalogue uses a different spelling or case for the code in some regions (for example `gift_card`) | Dict lookup is exact match | The `KeyError` shows exactly `'GIFT_CARD'`; US works with the same SKUs (assumption: same catalogue data) | Low | `SELECT DISTINCT region, tax_code FROM catalogue_skus WHERE sku LIKE 'GC-%';` |
| 3 | `cart.region` values do not match `tax_rates.region` for CA and UK, so `rates` is empty | Would also raise `KeyError` | Non-gift-card carts in CA and UK succeed, so their rates load | Low | Log `len(rates)` for a failing request |

### 3. Minimal fix
Add the missing rates with a new migration, and make a missing rate fail with a clear error instead of a bare `KeyError`.

```sql
-- migrations/0143_gift_card_rates_ca_uk.sql
-- Rate 0 assumes gift cards are not taxed at sale in CA and UK (assumption: confirm with Finance).
INSERT INTO tax_rates (region, tax_code, rate) VALUES
  ('CA', 'GIFT_CARD', 0),
  ('UK', 'GIFT_CARD', 0)
ON CONFLICT DO NOTHING;
```

```python
# billing/totals.py
class MissingTaxRate(Exception):
    def __init__(self, region, tax_code):
        super().__init__(f"No tax rate for tax_code={tax_code!r} in region={region!r}")
        self.region = region
        self.tax_code = tax_code

def _tax_for(line, rates, region):
    try:
        rate = rates[line.tax_code]
    except KeyError:
        raise MissingTaxRate(region, line.tax_code) from None
    return line.unit_price * line.quantity * rate

# in calculate_totals:
        tax += _tax_for(line, rates, region)
```

The failure is caused by missing reference data, so adding the rows fixes it for every cart. The named exception still fails loudly, so a future missing rate is easy to find in logs instead of being silently taxed at zero.

### 4. Regression test

```python
# tests/billing/test_totals.py
from decimal import Decimal
import pytest
from billing.totals import calculate_totals, MissingTaxRate
from tests.factories import make_line

@pytest.mark.parametrize("region", ["US", "CA", "UK"])
def test_gift_card_has_tax_rate_in_every_region(db, region):
    lines = [make_line(unit_price=Decimal("50.00"), quantity=1, tax_code="GIFT_CARD")]
    totals = calculate_totals(lines, region=region)
    assert totals.tax == Decimal("0.00")
    assert totals.total == Decimal("50.00")

def test_unknown_tax_code_raises_named_error(db):
    lines = [make_line(unit_price=Decimal("10.00"), quantity=1, tax_code="NOT_A_CODE")]
    with pytest.raises(MissingTaxRate):
        calculate_totals(lines, region="CA")
```

This assumes the `db` fixture applies all migrations and that a `make_line` factory exists (assumption). The CA and UK cases fail before the fix and pass after.

### 5. Blast radius
- Any other code that reads `load_rates()` with `rates[...]`, such as order confirmation, refunds or invoice generation (not shown; please share `billing/refunds.py` and invoice code if they use it).
- Any future tax code added to the catalogue without rows for every region. Add a CI check that every `tax_code` in the catalogue has a rate in every active region.

### 6. Mitigation now
Apply migration 0143 to production immediately; it is additive and safe to run before the code change ships. Customers in CA and UK with gift cards in their carts can check out as soon as the rows exist. Then ship the code change in the next deploy.
