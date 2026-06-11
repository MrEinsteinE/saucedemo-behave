"""Checkout flow: step one (information), step two (overview), complete."""
from __future__ import annotations

from selenium.webdriver.common.by import By

from pages.base_page import BasePage, Locator


class CheckoutPage(BasePage):
    # Step one: your information
    FIRST_NAME_INPUT: Locator = (By.CSS_SELECTOR, "[data-test='firstName']")
    LAST_NAME_INPUT: Locator = (By.CSS_SELECTOR, "[data-test='lastName']")
    POSTAL_CODE_INPUT: Locator = (By.CSS_SELECTOR, "[data-test='postalCode']")
    CONTINUE_BUTTON: Locator = (By.CSS_SELECTOR, "[data-test='continue']")
    ERROR_MESSAGE: Locator = (By.CSS_SELECTOR, "[data-test='error']")

    # Step two: overview
    FINISH_BUTTON: Locator = (By.CSS_SELECTOR, "[data-test='finish']")

    # Complete
    COMPLETE_HEADER: Locator = (By.CSS_SELECTOR, "[data-test='complete-header']")

    def wait_until_loaded(self) -> "CheckoutPage":
        self.find(self.FIRST_NAME_INPUT)
        return self

    def fill_information(self, first: str, last: str, postal_code: str) -> "CheckoutPage":
        self.type_text(self.FIRST_NAME_INPUT, first)
        self.type_text(self.LAST_NAME_INPUT, last)
        self.type_text(self.POSTAL_CODE_INPUT, postal_code)
        return self

    def continue_to_overview(self) -> "CheckoutPage":
        self.click(self.CONTINUE_BUTTON)
        return self

    def finish(self) -> "CheckoutPage":
        self.click(self.FINISH_BUTTON)
        return self

    def confirmation_message(self) -> str:
        return self.text_of(self.COMPLETE_HEADER)

    def error_message(self) -> str:
        return self.text_of(self.ERROR_MESSAGE)
