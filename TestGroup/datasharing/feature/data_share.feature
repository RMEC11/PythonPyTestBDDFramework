Feature: Sharing data globally

  Scenario: Refund should process
    Given I find recent orders in database
    When I issue a refund for the order
    Then Payment should get processed for the user

  Scenario: Refund failed
    When Refund on same order number
    Then Refund not success
