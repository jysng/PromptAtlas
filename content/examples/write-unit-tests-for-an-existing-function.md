## Input: function_code
# billing/proration.py
import calendar
from datetime import date
from decimal import Decimal, ROUND_HALF_UP


def prorated_charge(monthly_price: Decimal, start: date, today: date | None = None) -> Decimal:
    """Charge for the rest of the current month when a customer upgrades mid-month."""
    if monthly_price < 0:
        raise ValueError("monthly_price must be non-negative")
    today = today or date.today()
    if start < today:
        raise ValueError("start cannot be in the past")
    if start.month != today.month:
        return Decimal("0.00")  # future months are charged at renewal
    days_in_month = calendar.monthrange(start.year, start.month)[1]
    remaining = days_in_month - start.day + 1
    amount = monthly_price * remaining / days_in_month
    return amount.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

## Input: test_framework
Python 3.12, pytest, pytest's monkeypatch (no extra mocking libraries)

## Input: existing_test_example
# tests/billing/test_invoice_number.py
from datetime import date

import pytest

from billing.invoice_number import next_invoice_number


@pytest.mark.parametrize(
    "last, issued_on, expected",
    [
        ("INV-2026-0041", date(2026, 3, 2), "INV-2026-0042"),
        ("INV-2025-0999", date(2026, 1, 5), "INV-2026-0001"),
    ],
)
def test_next_invoice_number_increments_within_year_and_resets_on_new_year(last, issued_on, expected):
    assert next_invoice_number(last, issued_on) == expected


def test_next_invoice_number_rejects_malformed_input():
    with pytest.raises(ValueError):
        next_invoice_number("2026-41", date(2026, 3, 2))

## Output
### 1. Behaviour table

| # | Behaviour | Input class | Expected result | Test name |
|---|---|---|---|---|
| 1 | Charges the share of the month remaining, counting the start day | Typical: 30.00, start 16 Nov 2026 | 15.00 | `test_prorated_charge_charges_remaining_days_including_start_day` |
| 2 | First day charges the full price | Boundary: start 1 Nov | 30.00 | same parameterised test |
| 3 | Last day charges one day | Boundary: start 30 Nov | 1.00 | same parameterised test |
| 4 | Uses the real month length, including leap years | Feb 2027 (28 days), Feb 2028 (29 days) | 5.00 and 0.34 | `test_prorated_charge_uses_actual_days_in_month` |
| 5 | Rounds half up to the cent | 0.15 for 1 of 30 days = 0.005 | 0.01 | `test_prorated_charge_rounds_half_cent_up` |
| 6 | Zero price is free | 0.00 | 0.00 | `test_prorated_charge_returns_zero_for_free_plan` |
| 7 | Rejects negative prices | -1.00 | `ValueError` | `test_prorated_charge_rejects_negative_price` |
| 8 | Rejects a start date in the past | start before today | `ValueError` | `test_prorated_charge_rejects_start_in_the_past` |
| 9 | Starts in a later month cost nothing now | start 3 Dec, today 20 Nov | 0.00 | `test_prorated_charge_returns_zero_when_start_is_next_month` |
| 10 | Defaults to today's date | `today` omitted | uses `date.today()` | `test_prorated_charge_defaults_to_current_date` |
| 11 | Same month in a later year should cost nothing now | start 10 Nov 2027, today 10 Nov 2026 | 0.00 (actual: 30.00) | `test_prorated_charge_returns_zero_for_same_month_next_year` (xfail) |

### 2. Test file

```python
# tests/billing/test_proration.py
from datetime import date
from decimal import Decimal

import pytest

from billing import proration
from billing.proration import prorated_charge


@pytest.mark.parametrize(
    "start, expected",
    [
        (date(2026, 11, 16), Decimal("15.00")),
        (date(2026, 11, 1), Decimal("30.00")),
        (date(2026, 11, 30), Decimal("1.00")),
    ],
)
def test_prorated_charge_charges_remaining_days_including_start_day(start, expected):
    assert prorated_charge(Decimal("30.00"), start, today=date(2026, 11, 1)) == expected


@pytest.mark.parametrize(
    "start, expected",
    [
        (date(2027, 2, 15), Decimal("5.00")),  # 14 of 28 days
        (date(2028, 2, 29), Decimal("0.34")),  # 1 of 29 days
    ],
)
def test_prorated_charge_uses_actual_days_in_month(start, expected):
    today = start.replace(day=1)
    assert prorated_charge(Decimal("10.00"), start, today=today) == expected


def test_prorated_charge_rounds_half_cent_up():
    assert prorated_charge(Decimal("0.15"), date(2026, 11, 30), today=date(2026, 11, 30)) == Decimal("0.01")


def test_prorated_charge_returns_zero_for_free_plan():
    assert prorated_charge(Decimal("0.00"), date(2026, 11, 16), today=date(2026, 11, 16)) == Decimal("0.00")


def test_prorated_charge_rejects_negative_price():
    with pytest.raises(ValueError):
        prorated_charge(Decimal("-1.00"), date(2026, 11, 16), today=date(2026, 11, 16))


def test_prorated_charge_rejects_start_in_the_past():
    with pytest.raises(ValueError):
        prorated_charge(Decimal("30.00"), date(2026, 11, 15), today=date(2026, 11, 16))


def test_prorated_charge_returns_zero_when_start_is_next_month():
    assert prorated_charge(Decimal("30.00"), date(2026, 12, 3), today=date(2026, 11, 20)) == Decimal("0.00")


def test_prorated_charge_defaults_to_current_date(monkeypatch):
    class FrozenDate(date):
        @classmethod
        def today(cls):
            return cls(2026, 11, 16)

    monkeypatch.setattr(proration, "date", FrozenDate)
    assert prorated_charge(Decimal("30.00"), date(2026, 11, 16)) == Decimal("15.00")


@pytest.mark.xfail(reason="Only the month is compared, not the year; see 'Possible bugs found'", strict=True)
def test_prorated_charge_returns_zero_for_same_month_next_year():
    assert prorated_charge(Decimal("30.00"), date(2027, 11, 10), today=date(2026, 11, 10)) == Decimal("0.00")
```

### 3. Gaps and risks
- **Hidden clock.** The default path calls `date.today()`, which is the server's local date. The test patches the module's `date`, which works but is brittle. Smallest refactor: make `today` a required argument and let callers pass a date from a shared clock.
- **Time zones.** A customer upgrading at 23:30 in their time zone may be on a different date from the server. This cannot be tested without passing a time zone or an aware datetime.

### 4. Possible bugs found
- **Year ignored when comparing months.** `if start.month != today.month` treats 10 Nov 2027 as "this month" when today is 10 Nov 2026, so it returns 30.00 instead of 0.00. Exposed by `test_prorated_charge_returns_zero_for_same_month_next_year`, marked `xfail(strict=True)` so it starts failing loudly once fixed. Suggested fix: `if (start.year, start.month) != (today.year, today.month):`.
