*** Settings ***
Documentation     Test for the todos functionality regarding company.
Library    Collections
Library    resources/test_helpers_todos.py
Library    resources/test_helpers_events.py

*** Variables ***
${client}
${setup}
${factory}
${company_id}
${company_ess_ref}

*** test cases ***
Verify that there will be a TODO when a company has an invalid company number
    [Documentation]    Verify that a TODO is created when a company has an invalid company number.
    [Tags]  C_5794   TODO    EmployerEmployeeService
    Given I have created a company
    When I set an invalid company number
    Then A TODO event is created  event_type=CompanyValidatedPublicEvent   entity_id=${company_id}  key_to_check=COMPANY_NUMBER  id_field=${None}

Verify that there will be a TODO when the company name is missing
    [Documentation]    Verify that a TODO is created when the company name is missing.
    [Tags]  C_5795   TODO    EmployerEmployeeService
    Given I have created a company
    When I set an invalid company name
    Then A TODO event is created  event_type=CompanyValidatedPublicEvent   entity_id=${company_id}  key_to_check=NAME  id_field=${None}

Verify that there will be a TODO when the official language is missing
    [Documentation]    Verify that a TODO is created when the official language is missing.
    [Tags]  C_5796   TODO    EmployerEmployeeService
    Given I have created a company
    When I set an invalid official language for the company
    Then A TODO event is created  event_type=CompanyValidatedPublicEvent   entity_id=${company_id}  key_to_check=OFFICIAL_LANGUAGE  id_field=${None}

Verify that there will be a TODO when the company will change address
    [Documentation]   Verify that a TODO is created when the company will have an invalid country code.
    [Tags]  C_5797   TODO    EmployerEmployeeService
    Given I have created a company
    When I change the company address with an invalid country code
    Then A TODO event is created  event_type=CompanyValidatedPublicEvent   entity_id=${company_id}  key_to_check=ADDRESS_COUNTRY_CODE  id_field=${None}

*** Keywords ***
I have created a company
    ${c}=  Create Basic Company  client=${client}
    Set Suite Variable    ${factory}  ${c}[0]
    Set Suite Variable    ${setup}   ${c}[1]
    Log Dictionary   ${setup}
    Set Suite Variable    ${company_id}   ${setup}[company_id]
    Set Suite Variable    ${company_ess_ref}   ${setup}[company_ess_reference]

I set an invalid company number
    ${r}=  Set Incorrect Company Number   client=${client}   company_ess_ref=${company_ess_ref}
    Should Be Equal As Integers   ${r.status}   204

I set an invalid company name
    ${r}=  Set Incorrect Company Name   client=${client}   company_ess_ref=${company_ess_ref}
    Should Be Equal As Integers   ${r.status}  204

I set an invalid official language for the company
    ${r}=  Set Incorrect Language For Company   client=${client}   company_ess_ref=${company_ess_ref}
    Should Be Equal As Integers   ${r.status}   204

I change the company address with an invalid country code
    ${r}=  Set Incorrect Country Code For Company  client=${client}   company_ess_ref=${company_ess_ref}
    Should Be Equal As Integers   ${r.status}   204

A TODO event is created
    [Arguments]   ${event_type}   ${key_to_check}   ${entity_id}    ${id_field}
    ${event}=  Get Todo Events   client=${client}   event_type=${event_type}   entity_id=${entity_id}   id_field=${id_field}
    Should Not Be Empty   ${event}   msg=TODO event not found
    Log Dictionary   ${event}
    Should Contain   ${event}[validationErrors][0][valueByKey]   ${key_to_check}  msg=The TODO event does not contain the expected key ${key_to_check} in the validation errors