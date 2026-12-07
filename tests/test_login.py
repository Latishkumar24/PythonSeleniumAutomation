import json
from pathlib import Path

import pytest

from framework.pages.login_page import LoginPage


LOGIN_CASES = json.loads(
    (Path(__file__).parent / "data" / "login_cases.json").read_text(encoding="utf-8")
)


@pytest.mark.smoke
@pytest.mark.parametrize(
    "case",
    LOGIN_CASES,
    ids=[case["id"] for case in LOGIN_CASES],
)
def test_login_outcomes(driver, settings, case):
    inventory = LoginPage(driver, settings.timeout).open(settings.base_url).login(
        case["username"], case["password"]
    )

    if case["expected"] == "success":
        assert inventory.is_loaded(), "Expected the inventory page after successful login"
    else:
        assert "locked out" in LoginPage(driver, settings.timeout).error_message().lower()
