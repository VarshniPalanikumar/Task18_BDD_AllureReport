Feature: Zen portal login functionality

Background:
  Given user launches the zen portal

@positive
Scenario Outline: Successful Login
  When User enters valid credentials "<email>" "<password>"
  And User clicks on login button
  Then User should be navigated to dashboard
  And User logs out from the portal

Examples:
  | email                        | password   |
  | varshnipalanikumar@gmail.com | Varsh@1995 |


@negative
Scenario Outline: Unsuccessful Login
  When User enters invalid credentials "<email>" "<password>"
  And User clicks on login button
  Then Error message should be displayed

Examples:
  | email       | password |
  | abc@123.com |    123   |
