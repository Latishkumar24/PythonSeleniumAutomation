# Selenium + pytest UI test framework

This project is a reusable browser-automation example against [SauceDemo](https://www.saucedemo.com/), a public demo storefront intended for testing. The suite checks successful and locked-out login behavior, plus adding/removing products from the shopping cart. Its demo credentials and application behavior are controlled by the site owner, so the public demo may occasionally be unavailable or change.

## What is included

- **Page Object Model:** `framework/pages/` keeps locators and user actions out of test assertions.
- **Data-driven tests:** login scenarios are in `tests/data/login_cases.json`; cart tests use pytest parameterization.
- **Fixtures:** each test gets a fresh browser; shared settings and authenticated-page fixtures avoid repeated setup.
- **Markers:** `smoke` covers login; `regression` covers cart flows.
- **Parallel execution:** `pytest-xdist` can distribute tests across worker processes. Each worker creates its own browser.
- **HTML report:** `pytest-html` creates a self-contained report at `reports/report.html`. Failed test-call screenshots are embedded in the report.
- **Explicit waits:** page objects use Selenium explicit waits rather than fixed sleeps or implicit waits.
- **Browser setup:** Selenium Manager resolves the browser driver automatically; install Chrome or Firefox locally.

## Setup

From the project directory, create/activate a virtual environment and install dependencies:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

You need Python 3.10+ and an installed Chrome or Firefox browser. The default browser is headless Chrome.

## Run tests

```powershell
# Entire suite (also creates reports/report.html)
pytest

# Fast login checks
pytest -m smoke

# Cart coverage
pytest -m regression

# Run in parallel (choose a modest worker count for the shared demo site)
pytest -n 2

# Choose a browser, show its window, or point at a compatible deployment
pytest --browser firefox
pytest --headed
pytest --base-url https://www.saucedemo.com --timeout 15
```

The same options can be supplied through `BROWSER`, `BASE_URL`, and `WAIT_TIMEOUT` environment variables. CLI options take precedence. Supported browser values are `chrome` and `firefox`.

## Add coverage

Add a page class under `framework/pages/` for a new screen, put reusable screen interactions there, and keep assertions in `tests/test_*.py`. Add data rows to the relevant JSON file when a scenario differs only by input or expected outcome. Mark each test as `smoke` or `regression` so it can be selected independently. Test names and data IDs appear in the HTML report.

## Example credentials

The suite uses only the public SauceDemo test accounts:

- `standard_user` / `secret_sauce`
- `locked_out_user` / `secret_sauce`

These are demo credentials, not private account data.
