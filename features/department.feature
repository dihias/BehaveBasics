@smoke
Feature: Count total people in each department

  Scenario: Verify no. of people in each department
    Given a set of specific users
    | name | department |
    | didi | QA         |
    | dada | DEV        |
    | dod  | QA         |
    When we count the number of people in each department
    Then we will find two people in "QA"
    But we will find one person in "DEV"
