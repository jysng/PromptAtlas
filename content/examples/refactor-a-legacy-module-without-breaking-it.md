## Input: legacy_code
// lib/shipping.js  (2018, original author has left)
var db = require('./db');
var FREE_LIMIT = 50;

function calcShipping(cart, country, cb) {
  var weight = 0;
  for (var i = 0; i < cart.items.length; i++) {
    weight += cart.items[i].weight * cart.items[i].qty;
  }
  var cost;
  if (country == 'US') {
    if (cart.subtotal >= FREE_LIMIT) cost = 0;
    else if (weight < 1) cost = 4.99;
    else if (weight < 5) cost = 8.99;
    else cost = 8.99 + Math.ceil(weight - 5) * 1.5;
  } else if (country == 'UK') {
    if (weight < 2) cost = 6.5; else cost = 12;
  } else {
    cost = 25;
  }
  db.query('SELECT surcharge FROM remote_zips WHERE zip = ?', [cart.zip], function (err, rows) {
    if (rows && rows.length) cost += rows[0].surcharge;
    cart.shipping = cost;
    cb(null, Math.round(cost * 100) / 100);
  });
}
module.exports = { calcShipping: calcShipping };

## Input: refactor_goal
Move shipping rules into per-country config so we can add Canada without editing code, and make the module testable without a database.

## Input: test_framework
Jest 29, Node 20, jest.fn() for mocks

## Output
*The plan from step 3 has 6 steps. Step 2's characterization tests lock in two suspected bugs (database errors are ignored, and remote surcharges also apply to orders that qualified for free shipping); fixing them is deferred to separate, labelled PRs after this series.*

**PR 1**
- **Title:** [Refactor 1/6] Add characterization tests for calcShipping
- **Context:** First step toward per-country shipping config and testing without a database.
- **What changed:**
  - Added 16 Jest tests covering US weight bands, the $50 free threshold, UK bands, the $25 fallback and remote surcharges.
  - `db.query` is mocked with `jest.fn()`; no production code touched.
- **Behaviour change:** None.
- **How to review:** Check the expected values match today's behaviour, including the two tests marked "CHARACTERIZES CURRENT (POSSIBLY BUGGY) BEHAVIOUR".
- **Safety:** Test-only. Revert by deleting `shipping.test.js`.

**PR 2**
- **Title:** [Refactor 2/6] Inject the surcharge lookup into calcShipping
- **Context:** Lets tests and callers run without a database, toward configurable shipping rules.
- **What changed:**
  - New optional fourth argument `lookupSurcharge(zip, cb)`, defaulting to the existing `remote_zips` query.
  - Tests now pass a stub instead of mocking `./db`.
- **Behaviour change:** None.
- **How to review:** Confirm the default lookup runs the same SQL with the same parameters.
- **Safety:** All 16 characterization tests pass unchanged. Revert is a single-commit revert.

**PR 3**
- **Title:** [Refactor 3/6] Extract pure baseRate(cart, country) from calcShipping
- **Context:** Separates rate rules from I/O so they can move into config.
- **What changed:**
  - Weight and country rules moved into a pure `baseRate` function.
  - `calcShipping` now calls `baseRate`, then the surcharge lookup.
- **Behaviour change:** None.
- **How to review:** The rule block is moved, not edited; skim it and focus on the call site.
- **Safety:** Characterization tests plus 6 new direct tests on `baseRate`. Low revert cost.

**PR 4**
- **Title:** [Refactor 4/6] Move US, UK and fallback rates into shippingRates config
- **Context:** Core step toward adding countries without code changes.
- **What changed:**
  - New `config/shippingRates.js` describing weight bands, per-kg overage, free threshold and fallback per country.
  - `baseRate` reads from config instead of hard-coded `if` branches.
- **Behaviour change:** None. Values are copied exactly, including `8.99 + ceil(weight - 5) * 1.5` for US over 5 kg.
- **How to review:** Compare each config value with the deleted branch, line by line.
- **Safety:** All 22 tests pass. Revert restores the branches.

**PR 5**
- **Title:** [Refactor 5/6] Return a Promise from calcShipping, keep callback wrapper
- **Context:** Modernises the interface while keeping existing callers working.
- **What changed:**
  - New `calcShippingAsync` returning a Promise.
  - `calcShipping(cart, country, cb)` becomes a thin wrapper, still setting `cart.shipping`.
- **Behaviour change:** None for existing callers.
- **How to review:** Focus on the wrapper; check that rounding and the `cart.shipping` mutation are unchanged.
- **Safety:** Characterization tests run against both functions. Revert is self-contained.

**PR 6**
- **Title:** [Refactor 6/6] Add Canada shipping rates via config
- **Context:** Delivers the goal: a new country with no code changes.
- **What changed:**
  - Added a `CA` entry to `config/shippingRates.js` with rates from the logistics team's sheet.
  - Added tests for CA weight bands.
- **Behaviour change:** Yes. Canadian orders get CA rates instead of the $25 fallback. Gated by the `shipping_ca_rates` flag.
- **How to review:** Check the CA values against the logistics sheet linked in the ticket.
- **Safety:** CA tests plus all existing tests. Turn off the flag to revert.

**Series summary:** This series moves shipping rules out of hard-coded branches into per-country config and removes the direct database dependency, so the module can be fully unit tested. PRs 1 to 5 change structure only and are guarded by 16 characterization tests written before any code moved. PR 6 is the only behaviour change: Canada rates behind a flag, with the two suspected bugs to be fixed in separate follow-up PRs.
