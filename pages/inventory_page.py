"""Inventory (products) page: /inventory.html"""
from __future__ import annotations

from selenium.webdriver.common.by import By

from pages.base_page import BasePage, Locator


class InventoryPage(BasePage):
    TITLE: Locator = (By.CSS_SELECTOR, "[data-test='title']")
    SORT_SELECT: Locator = (By.CSS_SELECTOR, "[data-test='product-sort-container']")
    ITEM_NAMES: Locator = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    ITEM_PRICES: Locator = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")

    def wait_until_loaded(self) -> "InventoryPage":
        self.find(self.TITLE)
        return self

    def title_text(self) -> str:
        return self.text_of(self.TITLE)

    # ------------------------------------------------------------------
    # Sorting
    # ------------------------------------------------------------------
    def sort_by(self, option_label: str) -> "InventoryPage":
        """Sort using the visible option label, e.g. 'Price (low to high)'."""
        self.select_by_visible_text(self.SORT_SELECT, option_label)
        return self

    def product_names(self) -> list[str]:
        return [element.text for element in self.find_all(self.ITEM_NAMES)]

    def product_prices(self) -> list[float]:
        return [
            float(element.text.replace("$", ""))
            for element in self.find_all(self.ITEM_PRICES)
        ]

    # ------------------------------------------------------------------
    # Cart actions
    # ------------------------------------------------------------------
    def add_to_cart(self, product_name: str) -> "InventoryPage":
        locator: Locator = (
            By.CSS_SELECTOR,
            f"[data-test='add-to-cart-{self.product_slug(product_name)}']",
        )
        self.click(locator)
        return self

    def remove_from_cart(self, product_name: str) -> "InventoryPage":
        locator: Locator = (
            By.CSS_SELECTOR,
            f"[data-test='remove-{self.product_slug(product_name)}']",
        )
        self.click(locator)
        return self
