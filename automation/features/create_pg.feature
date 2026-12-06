@regression
Feature: PG management

  Background:
    Given the user is logged in as an owner
    When the user clicks on "PG List" link
    Then the text "PG List" should be visible

  @smoke
  Scenario: Owner creates a new PG with valid details
    When the user clicks on "Create PG"
    Then the text "Create PG" should be visible
    When the user fills "{{pg-name}}" on "PG name"
    And the user fills "{{small-integer}}" on "Total floors"
    And the user clicks on "Add PG"
    Then the stored "pg-name" should be visible

  Scenario: PG creation fails when required fields are empty
    When the user clicks on "Create PG"
    Then the button "Add PG" should be disabled
