Feature: Search functionality test

  @search @pom
  Scenario: Search for valid product
    Given I got navigate to Home page
    When Enter valid product name "HP" into search box
    And Click on Search icon
    Then Valid product should display in search result

  @search @smoke
  Scenario: Search for invalid product
    Given I got navigate to Home page
    When Enter invalid product name "Honda" into search box
    And Click on Search icon
    Then Proper message display for invalid search result

  @search @sanity
  Scenario: Search for blank input
    Given I got navigate to Home page
    When Enter nothing into search box
    And Click on Search icon
    Then Proper message display for blank search result