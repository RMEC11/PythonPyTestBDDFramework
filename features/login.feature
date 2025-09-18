Feature: Login Functionality Test

  @login @ddt
  Scenario Outline: Login with valid credentials
    Given I navigate to Login Page
    When I enter valid email as "<email>" and valid password as "<password>" into fields
    And Click on Login button
    Then I should get logged in
    Examples:
    |email                         |password    |
    |amotoorisampleone@gmail.com   | secondone  |
    |amotoorisampletwo@gmail.com   | secondtwo  |
    |amotoorisamplethree@gmail.com | secondthree  |


  @login @sanity
  Scenario: Login with valid email and Invalid password
    Given I navigate to Login Page
    When I enter valid Email and invalid password
    And Click on Login button
    Then I should get proper error message

  @login  @pom
  Scenario: Login with Invalid email and valid password
    Given I navigate to Login Page
    When I enter invalid Email and valid password
    And Click on Login button
    Then I should get proper error message

  @login @sanity
  Scenario: Login with Invalid Credentials
    Given I navigate to Login Page
    When I enter invalid Email and invalid password
    And Click on Login button
    Then I should get proper error message

  @login @smoke
  Scenario: Login without Credentials
    Given I navigate to Login Page
    When I dont enter Email and password
    And Click on Login button
    Then I should get proper error message