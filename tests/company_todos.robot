*** Settings ***
Documentation     Test for the todos functionality regarding company.
Test Setup  Pulsar cleanup
Test Teardown  Close Pulsar Client  ${pulsar_client}

Library    Collections
Library    resources/test_helpers_todos.py
Library    resources/test_helpers_events.py
Library    resources/test_helper_pulsar.py
Library    utils/json_helpers.py
Library    resources/api/pulsar/pulsar_cleanup.py

*** Variables ***
${client}
${pulsar_client}
${ENV}
${setup}
${factory}
${company_id}
${company_ess_ref}
${events}

*** test cases ***
Verify that there will be a TODO when a company has an invalid company number
    [Documentation]    Verify that a TODO is created when a company has an invalid company number.
    [Tags]  C_5794   TODO  Pulsar  Company  CompanyValidatedPublicEvent
    Given I have created a company
    When I set an invalid company number
    Then A TODO event is created
    And The TODO event contains the correct error company number
    And The pulsar TODO event is created for CompanyValidatedPublicEvent and ${company_id} checking COMPANY_NUMBER

Verify that there will be a TODO when the company name is missing
    [Documentation]    Verify that a TODO is created when the company name is missing.
    [Tags]  C_5795   TODO  Pulsar  Company  CompanyValidatedPublicEvent
    Given I have created a company
    When I set an invalid company name
    Then A TODO event is created
    And The TODO event contains the correct error name
    And The pulsar TODO event is created for CompanyValidatedPublicEvent and ${company_id} checking NAME
    
Verify that there will be a TODO when the official language is missing
    [Documentation]    Verify that a TODO is created when the official language is missing.
    [Tags]  C_5796   TODO  Pulsar  Company  CompanyValidatedPublicEvent
    Given I have created a company
    When I set an invalid official language for the company
    Then A TODO event is created
    And The TODO event contains the correct error official language
    And The pulsar TODO event is created for CompanyValidatedPublicEvent and ${company_id} checking OFFICIAL_LANGUAGE

Verify that there will be a TODO when the company will change address
    [Documentation]   Verify that a TODO is created when the company will have an invalid country code.
    [Tags]  C_5797   TODO  Pulsar  Company  CompanyValidatedPublicEvent
    Given I have created a company
    When I change the company address with an invalid country code
    Then A TODO event is created
    And The TODO event contains the correct error address country code
    And The pulsar TODO event is created for CompanyValidatedPublicEvent and ${company_id} checking ADDRESS_COUNTRY_CODE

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

A TODO event is created
    ${event}=   Get Todo event For Company   client=${client}   company_id=${company_id}
    Log List   ${event}
    Should not be empty   ${event}  msg=TODO event not found for the company
    Set Suite Variable    ${events}   ${event}

The TODO event contains the correct error ${error_to_check}
    ${event}=  Find Todo Event For Company  todo_events=${events}   company_ess_reference=${company_ess_ref}
    Should Not Be Empty   ${event}  msg=TODO event with the expected error ${error_to_check} not found
    Log Dictionary   ${event}

The pulsar TODO event is created for ${event_type} and ${entity_id} checking ${key_to_check}
    ${events}=  Pulsar Event Reader For Ess Ref  pulsar_client=${pulsar_client}  env=${ENV}  event_name=${event_type}  ess_reference=${entity_id}
    ${length}=  Get Length  ${events}
    Should Be True   ${length} > 0  msg=f"No todo item found for ${event_type} and key: ${entity_id}"
    ${result}=  Find In Todo Event  todo_events=${events}  ess_ref=${entity_id}  validation_err=${key_to_check}
    Log Dictionary  ${result}
    ${length}=  Get Length  ${result}
    Should Be True   ${length} > 0  msg="No validation error found for: ${key_to_check}"