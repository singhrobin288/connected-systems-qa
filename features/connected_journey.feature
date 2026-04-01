Feature: Connected Systems Journey
  As a supply chain operator
  I want to create inventory items via the API
  And process them through the storefront UI
  So that I can verify the end-to-end flow across connected systems

  Scenario: Item created via API is used to complete a storefront checkout
    Given a new pet is created in the Inventory System via the API
    And the pet data is verified in the Inventory System
    When I log into the Storefront
    And I add an item to the cart
    And I proceed to checkout
    And I complete the checkout using the pet data from the API
    Then the order should be confirmed successfully
