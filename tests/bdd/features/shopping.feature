Feature: Buy a tool

  Scenario Outline: Find a product by search and add it to the cart
    Given I am on the Toolshop home page
    When I search for "<keyword>"
    And I open "<product>" and add <quantity> to the cart
    Then the cart icon shows <quantity> items
    And in the cart, the line total equals unit price times <quantity>

    Examples:
      | keyword | product            | quantity |
      | pliers  | Combination Pliers | 2        |
      | hammer  | Claw Hammer        | 3        |
