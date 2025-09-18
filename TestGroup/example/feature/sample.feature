Feature: Login Page functionality

  Scenario: Check user logges in with valid user credentials
    Given User enter valid cred
    When Clicked on Login
    Then User succeessfully logged in
