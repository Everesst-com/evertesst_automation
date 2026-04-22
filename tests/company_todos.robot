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
${events}

*** test cases ***
Verify that there will be a TODO when a company has an invalid company number
    [Documentation]    Verify that a TODO is created when a company has an invalid company number.
    [Tags]  C_5794   TODO    EmployerEmployeeService
    Given I have created a company
    When I set an invalid company number
    Then A TODO event is created
    And The TODO event contains the correct error company number

Verify that there will be a TODO when the company name is missing
    [Documentation]    Verify that a TODO is created when the company name is missing.
    [Tags]  C_5795   TODO    EmployerEmployeeService
    Given I have created a company
    When I set an invalid company name
    Then A TODO event is created
    And The TODO event contains the correct error name
    
Verify that there will be a TODO when the official language is missing
    [Documentation]    Verify that a TODO is created when the official language is missing.
    [Tags]  C_5796   TODO    EmployerEmployeeService
    Given I have created a company
    When I set an invalid official language for the company
    Then A TODO event is created
    And The TODO event contains the correct error official language

Verify that there will be a TODO when the company will change address
    [Documentation]   Verify that a TODO is created when the company will have an invalid country code.
    [Tags]  C_5797   TODO    EmployerEmployeeService
    Given I have created a company
    When I change the company address with an invalid country code
    Then A TODO event is created
    And The TODO event contains the correct error address country code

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
    ${event}=   Get Todo event For Company   client=${client}   company_id=${company_id}
    Log List   ${event}
    Should not be empty   ${event}  msg=TODO event not found for the company
    Set Suite Variable    ${events}   ${event}

The TODO event contains the correct error ${error_to_check}
    ${event}=  Find Todo Event For Company  todo_events=${events}   company_ess_reference=${company_ess_ref}   error_to_check=${error_to_check}
    Should Not Be Empty   ${event}  msg=TODO event with the expected error ${error_to_check} not found
    Log Dictionary   ${event}