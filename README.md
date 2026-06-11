# saucedemo-behave

![BDD Tests](https://github.com/YOUR_GITHUB_USERNAME/saucedemo-behave/actions/workflows/bdd.yml/badge.svg)
<!-- ^ replace YOUR_GITHUB_USERNAME after pushing to GitHub -->

A Python BDD test-automation framework for [saucedemo.com](https://www.saucedemo.com)
built with **behave** (Gherkin) and **Selenium 4**, structured around the
**Page Object Model** with explicit waits only — zero `time.sleep()` calls.

**17 scenarios / 86 steps across 4 features**, all running green against the
live site, headless by default, with JUnit XML output and automatic
screenshot capture on failure.

## Why this exists

To demonstrate a production-shaped UI automation stack end to end:
readable Gherkin specs, thin step definitions, reusable page objects,
deterministic synchronization, tagged suites (`@smoke` / `@regression`),
and CI that publishes test artifacts.

## Architecture

```
 features/*.feature           features/steps/*.py             pages/*.py
 (Gherkin: WHAT)              (glue: thin, 1-2 lines)         (POM: HOW)
+--------------------+      +------------------------+      +-------------------+
| Scenario:          |      | @when('the user adds   |      | InventoryPage     |
|   add to cart      | ---> |   "{product}" ...')    | ---> |  .add_to_cart()   |
|   badge shows 1    |      |   page.add_to_cart(p)  |      |  .sort_by()       |
+--------------------+      +------------------------+      +---------+---------+
                                                                       |
 features/environment.py                                               v
+----------------------------------------------+      +-------------------------+
| before_scenario: launch Chrome (HEADLESS=1)  |      | BasePage                |
| after_scenario : screenshot on failure,      | ---> |  WebDriverWait helpers  |
|                  quit driver                 |      |  locators = By tuples   |
+----------------------------------------------+      |  NO time.sleep()        |
                                                       +-------------------------+
        |                                                          |
        v                                                          v
 reports/screenshots/*.png                            Selenium Manager -> chromedriver
 reports/junit/TESTS-*.xml                            https://www.saucedemo.com
```

Design decisions:

- **Fresh browser per scenario** — every scenario is order-independent and
  retry-safe; no shared session state between tests.
- **Locators as class constants** (`(By, value)` tuples) — one place to fix
  when the UI changes; all locators target stable `data-test` attributes.
- **Page methods return page objects** — steps read as chains and
  navigation is type-checked (`login()` returns `InventoryPage`).
- **Explicit waits only** — every find/click goes through `WebDriverWait`
  with expected conditions; assertions on async UI (cart badge) poll with
  the same wait, so there are no flaky sleeps to tune.
- **Regex step matcher where outlines need empty strings** — behave's
  default `parse` matcher cannot match `""`, which the negative login and
  missing-checkout-field examples require.

## Quick start

Prerequisites: Python 3.10+ and Google Chrome (Selenium Manager downloads
the matching chromedriver automatically — no manual driver setup).

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/saucedemo-behave.git
cd saucedemo-behave
python -m pip install -r requirements.txt

# full suite, headless (default)
python -m behave

# watch the browser
HEADLESS=0 python -m behave          # PowerShell: $env:HEADLESS="0"; python -m behave

# fast confidence pass
python -m behave --tags=@smoke

# full regression pass
python -m behave --tags=@regression

# one feature
python -m behave features/checkout.feature
```

## Tag strategy

| Tag           | Intent                                          | Scenarios |
|---------------|--------------------------------------------------|-----------|
| `@smoke`      | Critical paths: valid login, add-to-cart badge, cart contents, happy-path checkout | 4 |
| `@regression` | Negative paths and variants: invalid logins, all 4 sort orders, removals, missing checkout fields | 13 |
| `@wip`        | Excluded by default (`default_tags = not @wip` in `behave.ini`) | 0 |

Feature-level tags (`@login`, `@inventory`, `@cart`, `@checkout`) allow
slicing by functional area, e.g. `python -m behave --tags=@checkout`.

## Test coverage

| Feature             | Scenarios | Highlights |
|---------------------|-----------|------------|
| `login.feature`     | 4         | valid login; Scenario Outline: wrong password, locked-out user, empty credentials |
| `inventory.feature` | 6         | Scenario Outline: all 4 sort orders (name A-Z/Z-A, price low-high/high-low); badge add/remove counts |
| `cart.feature`      | 3         | cart contents, remove on cart page, badge consistency across pages |
| `checkout.feature`  | 4         | happy path to "Thank you for your order!"; Scenario Outline: each missing required field |

## Reports

- **JUnit XML** — written to `reports/junit/` on every run (configured in
  `behave.ini`), consumable by Jenkins/GitHub/any CI dashboard.
- **Failure screenshots** — `after_scenario` saves a full-page PNG to
  `reports/screenshots/<scenario>_<timestamp>.png` whenever a scenario
  fails or errors.

### Sample report screenshot

<!-- Add a screenshot of a behave run / CI artifact here, e.g.: -->
<!-- ![behave run](docs/sample-run.png) -->

```
4 features passed, 0 failed, 0 skipped
17 scenarios passed, 0 failed, 0 skipped
86 steps passed, 0 failed, 0 skipped
Took 0min 16.313s
```

## CI

`.github/workflows/bdd.yml` runs on every push/PR to `main`:
Ubuntu + Python 3.12 + stable Chrome, headless run of the full suite,
then uploads JUnit XML and any failure screenshots as build artifacts
(`if: always()`, so evidence survives red builds).

## Project layout

```
saucedemo-behave/
├── features/
│   ├── login.feature            # auth scenarios
│   ├── inventory.feature        # sorting + badge counts
│   ├── cart.feature             # cart page behaviour
│   ├── checkout.feature         # E2E purchase + validation
│   ├── environment.py           # hooks: driver lifecycle, HEADLESS flag, screenshot-on-failure
│   └── steps/
│       ├── login_steps.py
│       ├── inventory_steps.py
│       ├── cart_steps.py
│       └── checkout_steps.py
├── pages/
│   ├── base_page.py             # WebDriverWait helpers, shared header, slug util
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── .github/workflows/bdd.yml    # CI: headless run + artifact upload
├── behave.ini                   # paths, junit output, default tags
├── requirements.txt
└── README.md
```
