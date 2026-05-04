*** Settings ***
Library    api/pulsar/pulsar_client.py
Library    api/pulsar/pulsar_cleanup.py
Library    utils/json_helpers.py
Library    Collections

*** Variables ***
${client}
${ENV}
${result}


*** test cases ***

I can get pulsar events
    [Documentation]
    [Tags]  WIP
    # [Setup]
    # Pulsar cleanup
    Given I check all the pulsar events


*** Keywords ***
Pulsar cleanup
    Clean up  env=${ENV}

I check the pulsar events for reference
    ${events}=  Pulsar Event Reader For Ess Ref  env=${ENV}  event_name=payslip-created  ess_reference=87010926736
    Log List  ${events}
    ${length}=  Get Length  ${events}
    Should Be True  ${length} > 0  msg="No event found"

I check all the pulsar events
    ${events}=  Pulsar Event Reader  event=IndividualAccountCreatedPublicEvent  env=${ENV}
    Log List  ${events}