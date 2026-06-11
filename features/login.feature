@login
Feature: Login
  As a SauceDemo customer
  I want to sign in with my credentials
  So that I can shop the product catalog

  Background:
    Given the user is on the login page

  @smoke
  Scenario: Standard user logs in with valid credentials
    When the user logs in as "standard_user" with password "secret_sauce"
    Then the products page is displayed

  @regression
  Scenario Outline: Login is rejected for <case>
    When the user attempts to log in as "<username>" with password "<password>"
    Then a login error containing "<message>" is displayed

    Examples:
      | case                | username        | password     | message                                                      |
      | an invalid password | standard_user   | wrong_sauce  | Username and password do not match any user in this service |
      | a locked out user   | locked_out_user | secret_sauce | Sorry, this user has been locked out.                       |
      | missing credentials |                 |              | Username is required                                         |
