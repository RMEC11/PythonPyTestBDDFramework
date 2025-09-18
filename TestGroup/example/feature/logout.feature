Feature: Logout Page functionality

  Scenario: Check user logges out with valid user credentials
    Given Enter another set of invalid credentials for logout
    When Clicked for Logout
    Then Successfully logged out
