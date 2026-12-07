from collections.abc import Iterator

import pytest
import pytest_html
from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.remote.webdriver import WebDriver

from framework.config import Settings
from framework.pages.inventory_page import InventoryPage
from framework.pages.login_page import LoginPage


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        choices=("chrome", "firefox"),
        default=None,
        help="Browser to use; defaults to BROWSER or chrome.",
    )
    parser.addoption("--base-url", default=None, help="Application URL.")
    parser.addoption(
        "--timeout",
        type=float,
        default=None,
        help="Explicit-wait timeout in seconds.",
    )
    parser.addoption(
        "--headed",
        action="store_true",
        help="Run the browser with a visible window.",
    )


@pytest.fixture(scope="session")
def settings(pytestconfig) -> Settings:
    return Settings.from_pytest(pytestconfig)


@pytest.fixture
def driver(settings: Settings) -> Iterator[WebDriver]:
    if settings.browser == "chrome":
        options = webdriver.ChromeOptions()
        if settings.headless:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1440,1000")
        browser = webdriver.Chrome(options=options)
    else:
        options = webdriver.FirefoxOptions()
        if settings.headless:
            options.add_argument("-headless")
        browser = webdriver.Firefox(options=options)

    try:
        browser.implicitly_wait(0)
        browser.set_page_load_timeout(settings.timeout * 3)
        yield browser
    finally:
        browser.quit()


@pytest.fixture
def logged_in_inventory(driver: WebDriver, settings: Settings) -> InventoryPage:
    return LoginPage(driver, settings.timeout).open(settings.base_url).login(
        "standard_user", "secret_sauce"
    )


def pytest_sessionstart(session):
    session.config.rootpath.joinpath("reports").mkdir(exist_ok=True)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or not report.failed:
        return

    browser = item.funcargs.get("driver")
    if browser is None:
        return

    extras = getattr(report, "extras", [])
    try:
        extras.append(pytest_html.extras.png(browser.get_screenshot_as_base64()))
    except WebDriverException as error:
        extras.append(pytest_html.extras.text(f"Screenshot capture failed: {error}"))
    report.extras = extras
