"""Checkout steps. Regex matcher so outline examples may pass empty fields."""
from behave import step, then, use_step_matcher, when

use_step_matcher("re")


@step('the user starts checkout')
def step_start_checkout(context):
    context.checkout_page = context.cart_page.begin_checkout()


@when('the user enters checkout information "(?P<first>[^"]*)" "(?P<last>[^"]*)" "(?P<zip_code>[^"]*)"')
def step_enter_information(context, first, last, zip_code):
    context.checkout_page.fill_information(first, last, zip_code)


@when('the user continues to the checkout overview')
def step_continue(context):
    context.checkout_page.continue_to_overview()


@when('the user finishes checkout')
def step_finish(context):
    context.checkout_page.finish()


@then('the order confirmation "(?P<message>[^"]*)" is displayed')
def step_assert_confirmation(context, message):
    actual = context.checkout_page.confirmation_message()
    assert actual == message, f'Expected order confirmation "{message}" but got "{actual}"'


@then('a checkout error containing "(?P<message>[^"]*)" is displayed')
def step_assert_checkout_error(context, message):
    actual = context.checkout_page.error_message()
    assert message in actual, f'Expected checkout error containing "{message}" but got "{actual}"'
