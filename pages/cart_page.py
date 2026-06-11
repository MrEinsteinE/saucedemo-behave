"""Cart page: /cart.html"""
from __future__ import annotations

from selenium.webdriver.common.by import By

from pages.base_page import BasePage, Locator


class CartPage(BasePage):
    TITLE: Locator = (By.CSS_SELECTOR, "[data-test='title']")
    CART_ITEMS: Locator = (By.CSS_SELECTOR, "[data-test='inventory-item']")
    ITEM_NAMES: Locator = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    CHECKOUT_BUTTON: Locator = (By.CSS_SELECTOR, "[data-test='checkout']")

    def wait_until_loaded(self) -> "CartPage":
        self.wait.until(
            lambda _: self.text_of(self.TITLE) == "Your Cart",
            "Cart page did not load (title != 'Your Cart')",
        )
        return self

    def item_names(self) -> list[str]:
        return [element.text for element in self.find_all_now(self.ITEM_NAMES)]

    def item_count(self) -> int:
        return len(self.find_all_now(self.CART_ITEMS))

    def remove_item(self, product_name: str) -> "CartPage":
        locator: Locator = (
            By.CSS_SELECTOR,
            f"[data-test='remove-{self.product_slug(product_name)}']",
        )
        self.click(locator)
        self.wait.until(
            lambda _: product_name not in self.item_names(),
            f"'{product_name}' still present in cart after removal",
        )
        return self

    def begin_checkout(self) -> "CheckoutPage":  # noqa: F821
        from pages.checkout_page import CheckoutPage

        self.click(self.CHECKOUT_BUTTON)
        return CheckoutPage(self.driver).wait_until_loaded()
