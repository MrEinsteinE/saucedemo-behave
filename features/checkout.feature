@checkout
Feature: Checkout
  As a signed-in customer with items in my cart
  I want to complete the checkout flow
  So that my order is placed

  Background:
    Given the user is logged in as "standard_user"
    And the user adds "Sauce Labs Backpack" to the cart
    And the user opens the cart
    And the user starts checkout

  @smoke
  Scenario: Happy path checkout completes the order
    When the user enters checkout information "Einstein" "Ellandala" "500001"
    And the user continues to the checkout overview
    And the user finishes checkout
    Then the order confirmation "Thank you for your order!" is displayed

  @regression
  Scenario Outline: Checkout is blocked when <missing field> is missing
    When the user enters checkout information "<first>" "<last>" "<zip>"
    And the user continues to the checkout overview
    Then a checkout error containing "<message>" is displayed

    Examples:
      | missing field | first    | last      | zip    | message                 |
      | first name    |          | Ellandala | 500001 | First Name is required  |
      | last name     | Einstein |           | 500001 | Last Name is required   |
      | postal code   | Einstein | Ellandala |        | Postal Code is required |
