"""Login page: https://www.saucedemo.com/"""
from __future__ import annotations

from selenium.webdriver.common.by import By

from pages.base_page import BasePage, Locator


class LoginPage(BasePage):
    URL = "https://www.saucedemo.com/"

    USERNAME_INPUT: Locator = (By.ID, "user-name")
    PASSWORD_INPUT: Locator = (By.ID, "password")
    LOGIN_BUTTON: Locator = (By.ID, "login-button")
    ERROR_MESSAGE: Locator = (By.CSS_SELECTOR, "[data-test='error']")

    def open(self) -> "LoginPage":
        self.driver.get(self.URL)
        self.find(self.USERNAME_INPUT)
        return self

    def login(self, username: str, password: str) -> "InventoryPage":  # noqa: F821
        """Log in with valid credentials and land on the inventory page."""
        self._submit_credentials(username, password)
        from pages.inventory_page import InventoryPage

        return InventoryPage(self.driver).wait_until_loaded()

    def login_expecting_error(self, username: str, password: str) -> "LoginPage":
        """Submit credentials that should be rejected; stay on the login page."""
        self._submit_credentials(username, password)
        return self

    def error_message(self) -> str:
        return self.text_of(self.ERROR_MESSAGE)

    def _submit_credentials(self, username: str, password: str) -> None:
        self.type_text(self.USERNAME_INPUT, username)
        self.type_text(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)
