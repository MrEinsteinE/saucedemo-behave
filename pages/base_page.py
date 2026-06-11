"""Shared base for all page objects.

Every interaction goes through an explicit WebDriverWait — there is no
time.sleep() anywhere in this framework. Locators are (By, value) tuples
declared as class constants on each page object.
"""
from __future__ import annotations

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

DEFAULT_TIMEOUT = 10

Locator = tuple[str, str]


class BasePage:
    """Common wait/find/click helpers plus the global header (cart badge)."""

    # Header elements present on every authenticated page
    CART_LINK: Locator = (By.CSS_SELECTOR, "[data-test='shopping-cart-link']")
    CART_BADGE: Locator = (By.CSS_SELECTOR, "[data-test='shopping-cart-badge']")

    def __init__(self, driver: WebDriver, timeout: int = DEFAULT_TIMEOUT) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    # ------------------------------------------------------------------
    # Find helpers
    # ------------------------------------------------------------------
    def find(self, locator: Locator) -> WebElement:
        """Wait for an element to be visible and return it."""
        return self.wait.until(
            EC.visibility_of_element_located(locator),
            message=f"Element not visible within {DEFAULT_TIMEOUT}s: {locator}",
        )

    def find_all(self, locator: Locator) -> list[WebElement]:
        """Wait for at least one matching element, then return all matches."""
        self.wait.until(
            EC.presence_of_element_located(locator),
            message=f"No element present within {DEFAULT_TIMEOUT}s: {locator}",
        )
        return self.driver.find_elements(*locator)

    def find_all_now(self, locator: Locator) -> list[WebElement]:
        """Return all current matches without waiting (may be empty)."""
        return self.driver.find_elements(*locator)

    # ------------------------------------------------------------------
    # Interaction helpers
    # ------------------------------------------------------------------
    def click(self, locator: Locator) -> None:
        self.wait.until(
            EC.element_to_be_clickable(locator),
            message=f"Element not clickable within {DEFAULT_TIMEOUT}s: {locator}",
        ).click()

    def type_text(self, locator: Locator, text: str) -> None:
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def select_by_visible_text(self, locator: Locator, text: str) -> None:
        Select(self.find(locator)).select_by_visible_text(text)

    def text_of(self, locator: Locator) -> str:
        return self.find(locator).text

    # ------------------------------------------------------------------
    # Header / cart badge (shared across pages)
    # ------------------------------------------------------------------
    def cart_badge_count(self) -> int:
        """Current badge number; 0 when the badge is not rendered."""
        badges = self.find_all_now(self.CART_BADGE)
        return int(badges[0].text) if badges else 0

    def wait_for_badge_count(self, expected: int) -> bool:
        """Wait until the badge shows `expected` (0 = badge absent)."""
        try:
            if expected == 0:
                return bool(
                    self.wait.until(EC.invisibility_of_element_located(self.CART_BADGE))
                )
            return bool(self.wait.until(lambda _: self.cart_badge_count() == expected))
        except TimeoutException:
            return False

    def go_to_cart(self) -> "CartPage":  # noqa: F821 - resolved via local import
        from pages.cart_page import CartPage

        self.click(self.CART_LINK)
        return CartPage(self.driver).wait_until_loaded()

    # ------------------------------------------------------------------
    # Utilities
    # ------------------------------------------------------------------
    @staticmethod
    def product_slug(product_name: str) -> str:
        """saucedemo data-test ids are the product name lowercased, hyphenated."""
        return product_name.lower().replace(" ", "-")
