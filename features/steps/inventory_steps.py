"""Inventory page steps: sorting and cart-badge behaviour."""
from behave import step, then, use_step_matcher, when

from pages.base_page import BasePage

use_step_matcher("parse")


@step('the user adds "{product}" to the cart')
def step_add_to_cart(context, product):
    context.inventory_page.add_to_cart(product)


@when('the user removes "{product}" on the inventory page')
def step_remove_from_inventory(context, product):
    context.inventory_page.remove_from_cart(product)


@when('the user sorts products by "{option}"')
def step_sort_products(context, option):
    context.inventory_page.sort_by(option)


@then('products are displayed in {order} order')
def step_assert_sorted(context, order):
    inventory = context.inventory_page
    descending = order.endswith("descending")
    if order.startswith("name"):
        actual = inventory.product_names()
        expected = sorted(actual, reverse=descending)
    elif order.startswith("price"):
        actual = inventory.product_prices()
        expected = sorted(actual, reverse=descending)
    else:
        raise AssertionError(f"Unknown sort order in feature file: {order!r}")
    assert actual == expected, (
        f"Products are not in {order} order.\n  Actual:   {actual}\n  Expected: {expected}"
    )


@then('the cart badge count is {count:d}')
def step_assert_badge_count(context, count):
    page = BasePage(context.driver)
    assert page.wait_for_badge_count(count), (
        f"Expected cart badge to show {count} but it shows {page.cart_badge_count()}"
    )


@then('the cart badge is not displayed')
def step_assert_no_badge(context):
    page = BasePage(context.driver)
    assert page.wait_for_badge_count(0), (
        f"Expected no cart badge but it shows {page.cart_badge_count()}"
    )
