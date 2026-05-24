Feature: API Challenges Automation Practice

  Scenario: Create a new todo entity successfully
    Given The API challenges server is available
    When I create a new challenger tracking session
    And I POST a new todo item with title "Learn BDD Framework" and description "Using Python requests"
    Then The API response status code should be 201
    And The response body should contain the created item text