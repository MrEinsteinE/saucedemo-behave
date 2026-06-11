"""Cart page steps."""
from behave import step, then, use_step_matcher, when

from pages.base_page import BasePage

use_step_matcher("parse")


@step('the user opens the cart')
def step_open_cart(context):
    context.cart_page = BasePage(context.driver).go_to_cart()


@when('the user removes "{product}" from the cart')
def step_remove_from_cart(context, product):
    context.cart_page.remove_item(product)


@then('the cart contains {count:d} items')
@then('the cart contains {count:d} item')
def step_assert_cart_count(context, count):
    actual = context.cart_page.item_count()
    assert actual == count, (
        f"Expected {count} item(s) in cart but found {actual}: {context.cart_page.item_names()}"
    )


@then('the cart contains "{product}"')
def step_assert_cart_has(context, product):
    names = context.cart_page.item_names()
    assert product in names, f'Expected "{product}" in cart but cart has: {names}'


@then('the cart does not contain "{product}"')
def step_assert_cart_missing(context, product):
    names = context.cart_page.item_names()
    assert product not in names, f'Did not expect "{product}" in cart but cart has: {names}'
