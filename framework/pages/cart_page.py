from selenium.webdriver.common.by import By

from framework.pages.base_page import BasePage


class CartPage(BasePage):
    CART_LIST = (By.CSS_SELECTOR, ".cart_list")
    CART_ITEMS = (By.CSS_SELECTOR, ".cart_item")
    PRODUCT_NAME = (By.CSS_SELECTOR, ".inventory_item_name")
    REMOVE_BUTTON = (By.CSS_SELECTOR, "button.cart_button")

    def product_names(self) -> list[str]:
        self.wait_for_visible(self.CART_LIST)
        return [
            item.find_element(*self.PRODUCT_NAME).text
            for item in self.driver.find_elements(*self.CART_ITEMS)
        ]

    def remove_product(self, product_name: str) -> None:
        for item in self.driver.find_elements(*self.CART_ITEMS):
            if item.find_element(*self.PRODUCT_NAME).text == product_name:
                item.find_element(*self.REMOVE_BUTTON).click()
                self.wait.until(lambda _driver: product_name not in self.product_names())
                return
        raise LookupError(f"Product not found in cart: {product_name}")
