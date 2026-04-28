*** Settings ***
Library    api/pulsar/pulsar_client.py
Library    utils/json_helpers.py
Library    Collections

*** Variables ***
${client}
${result}


*** test cases ***

I can get pulsar events
    [Documentation]
    [Tags]  WIP
    Given I check the pulsar events


*** Keywords ***
I check the pulsar events
    ${events}=  Pulsar Wage Calculation Events Reader
    Log List  ${events}