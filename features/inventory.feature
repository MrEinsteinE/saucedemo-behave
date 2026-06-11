@inventory
Feature: Product inventory
  As a signed-in customer
  I want to sort the catalog and manage the cart from the product grid
  So that I can find and select products quickly

  Background:
    Given the user is logged in as "standard_user"

  @regression
  Scenario Outline: Sort products by <option>
    When the user sorts products by "<option>"
    Then products are displayed in <order> order

    Examples:
      | option              | order            |
      | Name (A to Z)       | name ascending   |
      | Name (Z to A)       | name descending  |
      | Price (low to high) | price ascending  |
      | Price (high to low) | price descending |

  @smoke
  Scenario: Cart badge counts items added from the inventory page
    When the user adds "Sauce Labs Backpack" to the cart
    Then the cart badge count is 1
    When the user adds "Sauce Labs Bike Light" to the cart
    Then the cart badge count is 2

  @regression
  Scenario: Cart badge updates when items are removed on the inventory page
    When the user adds "Sauce Labs Backpack" to the cart
    And the user adds "Sauce Labs Bolt T-Shirt" to the cart
    And the user removes "Sauce Labs Backpack" on the inventory page
    Then the cart badge count is 1
    When the user removes "Sauce Labs Bolt T-Shirt" on the inventory page
    Then the cart badge is not displayed
