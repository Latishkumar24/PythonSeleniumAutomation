from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC

from framework.pages.base_page import BasePage
from framework.pages.cart_page import CartPage


class InventoryPage(BasePage):
    INVENTORY_LIST = (By.CSS_SELECTOR, '[data-test="inventory-list"]')
    INVENTORY_ITEMS = (By.CSS_SELECTOR, ".inventory_item")
    PRODUCT_NAME = (By.CSS_SELECTOR, ".inventory_item_name")
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, "button.btn_inventory")
    CART_LINK = (By.CSS_SELECTOR, '[data-test="shopping-cart-link"]')
    CART_BADGE = (By.CSS_SELECTOR, '[data-test="shopping-cart-badge"]')

    def is_loaded(self) -> bool:
        self.wait_for_visible(self.INVENTORY_LIST)
        return True

    def _product_card(self, product_name: str) -> WebElement:
        self.wait_for_visible(self.INVENTORY_LIST)
        for card in self.driver.find_elements(*self.INVENTORY_ITEMS):
            name = card.find_element(*self.PRODUCT_NAME).text
            if name == product_name:
                return card
        raise NoSuchElementException(f"Product not found in inventory: {product_name}")

    def add_product(self, product_name: str) -> None:
        self._product_card(product_name).find_element(*self.ADD_TO_CART_BUTTON).click()

    def cart_count(self) -> int:
        badges = self.driver.find_elements(*self.CART_BADGE)
        return int(badges[0].text) if badges else 0

    def wait_for_cart_count(self, expected: int) -> int:
        self.wait.until(lambda _driver: self.cart_count() == expected)
        return expected

    def open_cart(self) -> CartPage:
        self.click(self.CART_LINK)
        return CartPage(self.driver, self.timeout)
