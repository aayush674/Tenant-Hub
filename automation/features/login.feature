@smoke
Feature: Admin login

  Scenario: Admin logs in with valid credentials
    Given the user is on login page
    When the user logs in with valid credentials
    Then the text "Dashboard" should be visible

  Scenario: Login fails with a wrong password
    Given the user is on login page
    When the user logs in with email "aayush@gmail.com" and password "password2"
    Then the text "Invalid email or password." should be visible
