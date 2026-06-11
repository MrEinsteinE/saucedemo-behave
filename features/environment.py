"""behave hooks: driver lifecycle, headless flag, screenshot-on-failure.

- HEADLESS=1 (default) runs Chrome headless; HEADLESS=0 opens a real window.
- A fresh browser per scenario keeps tests order-independent.
- Failed scenarios drop a PNG into reports/screenshots/.
"""
from __future__ import annotations

import os
import re
from datetime import datetime
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

SCREENSHOT_DIR = Path("reports") / "screenshots"


def before_all(context):
    context.headless = os.getenv("HEADLESS", "1") != "0"
    SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)


def before_scenario(context, scenario):
    context.driver = _build_driver(headless=context.headless)


def after_scenario(context, scenario):
    driver = getattr(context, "driver", None)
    if driver is None:
        return
    try:
        # behave 1.3+ reports assertion failures as "failed" and unexpected
        # exceptions as "error" — capture evidence for both.
        if scenario.status.name in ("failed", "error", "hook_error"):
            driver.save_screenshot(str(_screenshot_path(scenario)))
    finally:
        driver.quit()
        context.driver = None


def _build_driver(headless: bool) -> webdriver.Chrome:
    options = Options()
    if headless:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1400,1000")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")  # required on CI containers
    options.add_argument("--disable-dev-shm-usage")
    # Suppress Chrome password-manager popups that steal focus on login
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    )
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    driver = webdriver.Chrome(options=options)  # Selenium Manager fetches the driver
    driver.set_page_load_timeout(30)
    return driver


def _screenshot_path(scenario) -> Path:
    safe_name = re.sub(r"[^A-Za-z0-9_-]+", "_", scenario.name).strip("_")
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    return SCREENSHOT_DIR / f"{safe_name}_{timestamp}.png"
