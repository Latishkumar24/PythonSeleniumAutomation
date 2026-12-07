from selenium.webdriver.common.by import By

from framework.pages.base_page import BasePage
from framework.pages.inventory_page import InventoryPage


class LoginPage(BasePage):
    USERNAME = (By.CSS_SELECTOR, '[data-test="username"]')
    PASSWORD = (By.CSS_SELECTOR, '[data-test="password"]')
    LOGIN_BUTTON = (By.CSS_SELECTOR, '[data-test="login-button"]')
    ERROR_MESSAGE = (By.CSS_SELECTOR, '[data-test="error"]')

    def open(self, base_url: str) -> "LoginPage":
        self.driver.get(base_url)
        self.wait_for_visible(self.USERNAME)
        return self

    def login(self, username: str, password: str) -> InventoryPage:
        self.type_text(self.USERNAME, username)
        self.type_text(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)
        return InventoryPage(self.driver, self.timeout)

    def error_message(self) -> str:
        return self.wait_for_visible(self.ERROR_MESSAGE).text
