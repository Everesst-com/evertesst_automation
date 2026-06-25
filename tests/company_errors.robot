*** Settings ***
Documentation     Test for the error functionality regarding company.
Test Setup  Pulsar cleanup
Test Teardown  Close Pulsar Client  ${pulsar_client}

Library    resources/test_helpers_todos.py
Library    resources/test_helpers_events.py
Library    resources/test_helper_pulsar.py
Library    utils/json_helpers.py
Library    resources/api/pulsar/pulsar_cleanup.py
Library    ExceptionTracebackListener.py   ${report_created}   ERROR
Library    Collections

*** Variables ***
${client}
${report_created}
${pulsar_client}
${ENV}
${setup}
${factory}
${company_id}
${company_ess_ref}
${events}

*** test cases ***
Verify that there will be an error event when a company has an invalid company number
    [Documentation]    Verify that an error event is created when a company has an invalid company number.
    [Tags]  C_5794   TODO  Pulsar  Company  CompanyValidatedPublicEvent
    Given I have created a company
    When I set an invalid company number
    Then an error event is created internally
    And The pulsar event CompanyValidatedPublicEvent is created for ${company_id} checking on error COMPANY_NUMBER

Verify that there will be an error event when the company name is missing
    [Documentation]    Verify that an error event is created when the company name is missing.
    [Tags]  C_5795   TODO  Pulsar  Company  CompanyValidatedPublicEvent
    Given I have created a company
    When I set an invalid company name
    Then an error event is created internally
    And The pulsar event CompanyValidatedPublicEvent is created for ${company_id} checking on error NAME

Verify that there will be an error event when the official language is missing
    [Documentation]    Verify that an error event is created when the official language is missing.
    [Tags]  C_5796   TODO  Pulsar  Company  CompanyValidatedPublicEvent
    Given I have created a company
    When I set an invalid official language for the company
    Then an error event is created internally
    And The pulsar event CompanyValidatedPublicEvent is created for ${company_id} checking on error OFFICIAL_LANGUAGE

Verify that there will be an error event when the company will change address
    [Documentation]   Verify that an error event is created when the company will have an invalid country code.
    [Tags]  C_5797   TODO  Pulsar  Company  CompanyValidatedPublicEvent
    Given I have created a company
    When I change the company address with an invalid country code
    Then an error event is created internally
    And The pulsar event CompanyValidatedPublicEvent is created for ${company_id} checking on error ADDRESS_COUNTRY_CODE

*** Keywords ***
Pulsar cleanup
    ${pulsar_client}=  Open Pulsar Client  allow_log=True
    Clean up  env=${ENV}  pulsar_client=${pulsar_client}
    ${pulsar_client}=  Open Pulsar Client
    Set Suite Variable  ${pulsar_client}  ${pulsar_client}

I have created a company
    ${c}=  Create Basic Company  client=${client}
    Set Suite Variable    ${factory}  ${c}[0]
    Set Suite Variable    ${setup}   ${c}[1]
    Log Dictionary   ${setup}
    Set Suite Variable    ${company_id}   ${setup}[company_id]
    Set Suite Variable    ${company_ess_ref}   ${setup}[company_ess_reference]
    Capture Created Data    company   ${setup}[company]

I set an invalid company number
    ${r}=  Set Incorrect Company Number   client=${client}   company_id=${company_id}
    Should Be Equal As Integers   ${r.status}   204

I set an invalid company name
    ${r}=  Set Incorrect Company Name   client=${client}   company_id=${company_id}
    Should Be Equal As Integers   ${r.status}  204

I set an invalid official language for the company
    ${r}=  Set Incorrect Language For Company   client=${client}   company_id=${company_id}
    Should Be Equal As Integers   ${r.status}   204

I change the company address with an invalid country code
    ${r}=  Set Incorrect Country Code For Company  client=${client}   company_id=${company_id}
    Should Be Equal As Integers   ${r.status}   204

an error event is created internally
    ${event}=   Get Todo event For Company   client=${client}   company_id=${company_id}
    Log List   ${event}
    Should not be empty   ${event}  msg=error event not found for the company
    Set Suite Variable    ${events}   ${event}

The pulsar event ${event_type} is created for ${entity_id} checking on error ${key_to_check}
    ${events}=  Pulsar Event Reader For Ess Ref  pulsar_client=${pulsar_client}  env=${ENV}  event_name=${event_type}  ess_reference=${entity_id}
    ${length}=  Get Length  ${events}
    Should Be True   ${length} > 0  msg=f"No error item found for ${event_type} and key: ${entity_id}"
    ${result}=  Find In Todo Event  todo_events=${events}  ess_ref=${entity_id}  validation_err=${key_to_check}
    Log Dictionary  ${result}
    ${length}=  Get Length  ${result}
    Should Be True   ${length} > 0  msg="No validation error found for: ${key_to_check}"