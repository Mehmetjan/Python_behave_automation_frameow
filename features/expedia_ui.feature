Feature: Expedia Hotel Search UI Automation

  Scenario: Search for a hotel without logging in
    Given I navigate to the Expedia homepage
    When I search for hotels in "Miami, FL"
    Then Search results should be displayed containing available hotels