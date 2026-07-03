*** Settings ***
Documentation     Test for the error functionality regarding company.
Resource   tests/resources/pulsar.resource

Test Setup  Pulsar cleanup
Test Teardown  Close Pulsar Client  ${pulsar_client}

Library    resources/test_helpers_todos.py
Library    utils/json_helpers.py
Library    ExceptionTracebackListener.py   ${report_created}   ERROR

*** Variables ***
${report_created}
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