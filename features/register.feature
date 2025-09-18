Feature: Register Account Functionality

  Background:
    Given I navigate to register page

  @register @datatable
  Scenario: Register with mandatory fields

    When I entered mandatory fields
    |fname|lname|telephone|password|
    |RMEC | 2025|1234567890|12345  |
    And I clicked on Continue button
    Then Account should get created

  @register @smoke
  Scenario: Register with all fields

    When I entered all fields
    And I clicked on Continue button
    Then Account should get created

  @register @smoke
  Scenario: Register with duplicate email

    When I entered all fields except email
    And I entered already exists emails
    And I clicked on Continue button
    Then I should get proper message for existed email

  @register @pom
  Scenario: Register without providing any details

    When I dont entered any mandatory fields
    And I clicked on Continue button
    Then I should get proper error message for blank fields
