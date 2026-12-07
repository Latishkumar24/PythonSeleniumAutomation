import os
from dataclasses import dataclass

import pytest


DEFAULT_BASE_URL = "https://www.saucedemo.com"
DEFAULT_TIMEOUT = 10.0


@dataclass(frozen=True)
class Settings:
    base_url: str
    browser: str
    timeout: float
    headless: bool

    @classmethod
    def from_pytest(cls, config: pytest.Config) -> "Settings":
        browser = (config.getoption("--browser") or os.getenv("BROWSER", "chrome")).lower()
        if browser not in {"chrome", "firefox"}:
            raise ValueError("Browser must be 'chrome' or 'firefox'.")

        base_url = config.getoption("--base-url") or os.getenv("BASE_URL", DEFAULT_BASE_URL)
        base_url = base_url.rstrip("/")
        if not base_url.startswith(("http://", "https://")):
            raise ValueError("Base URL must start with http:// or https://.")

        timeout_option = config.getoption("--timeout")
        timeout = timeout_option if timeout_option is not None else float(
            os.getenv("WAIT_TIMEOUT", str(DEFAULT_TIMEOUT))
        )
        if timeout <= 0:
            raise ValueError("Wait timeout must be greater than zero.")

        return cls(
            base_url=base_url,
            browser=browser,
            timeout=timeout,
            headless=not config.getoption("--headed"),
        )
