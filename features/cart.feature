@cart
Feature: Shopping cart
  As a signed-in customer
  I want the cart page to reflect exactly what I selected
  So that I can review my order before checkout

  Background:
    Given the user is logged in as "standard_user"

  @smoke
  Scenario: Items added on the inventory page appear in the cart
    When the user adds "Sauce Labs Backpack" to the cart
    And the user adds "Sauce Labs Fleece Jacket" to the cart
    And the user opens the cart
    Then the cart contains 2 items
    And the cart contains "Sauce Labs Backpack"
    And the cart contains "Sauce Labs Fleece Jacket"

  @regression
  Scenario: Removing an item on the cart page updates cart and badge
    When the user adds "Sauce Labs Backpack" to the cart
    And the user adds "Sauce Labs Onesie" to the cart
    And the user opens the cart
    And the user removes "Sauce Labs Onesie" from the cart
    Then the cart contains 1 item
    And the cart does not contain "Sauce Labs Onesie"
    And the cart badge count is 1

  @regression
  Scenario: Cart badge stays consistent between inventory and cart pages
    When the user adds "Sauce Labs Bike Light" to the cart
    Then the cart badge count is 1
    When the user opens the cart
    Then the cart contains 1 item
    And the cart badge count is 1
