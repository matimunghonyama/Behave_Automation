Feature: OrangeHRM Employee Management

  Scenario: Create a new employee and assign leave
    Given I am logged into OrangeHRM as "Admin"
    When I create a new employee named "Behave" "User"
    And I assign "CAN - Bereavement" leave from "2026-10-10" to "2026-10-11"
    Then the leave should be successfully assigned