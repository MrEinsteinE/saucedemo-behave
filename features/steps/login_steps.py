"""Login steps. Uses the regex matcher so Scenario Outline examples may pass
empty strings (the default parse matcher cannot match "")."""
from behave import given, then, use_step_matcher, when

from pages.login_page import LoginPage

use_step_matcher("re")


@given('the user is on the login page')
def step_open_login_page(context):
    context.login_page = LoginPage(context.driver).open()


@given('the user is logged in as "(?P<username>[^"]+)"')
def step_logged_in(context, username):
    context.login_page = LoginPage(context.driver).open()
    context.inventory_page = context.login_page.login(username, "secret_sauce")


@when('the user logs in as "(?P<username>[^"]*)" with password "(?P<password>[^"]*)"')
def step_login(context, username, password):
    context.inventory_page = context.login_page.login(username, password)


@when('the user attempts to log in as "(?P<username>[^"]*)" with password "(?P<password>[^"]*)"')
def step_login_expecting_error(context, username, password):
    context.login_page.login_expecting_error(username, password)


@then('the products page is displayed')
def step_assert_products_page(context):
    title = context.inventory_page.title_text()
    assert title == "Products", f'Expected products page title "Products" but got "{title}"'


@then('a login error containing "(?P<message>[^"]*)" is displayed')
def step_assert_login_error(context, message):
    actual = context.login_page.error_message()
    assert message in actual, f'Expected login error containing "{message}" but got "{actual}"'
