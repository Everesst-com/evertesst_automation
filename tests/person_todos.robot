*** Settings ***
Documentation     Test for the todos functionality regarding employees.
Library    Collections
Library    resources/test_helpers_todos.py
Library    resources/test_helpers_events.py

*** Variables ***
${client}
${person}
${factory}
${company}
${events}

*** test cases ***
Verify that there will be a TODO when an employee changes address to an incorrect address
    [Documentation]    Verify that a TODO is created when an employee changes their address to an incorrect address.
    [Tags]  C_5836  TODO    EmployerEmployeeService
    Given I have a created an employee
    When I change the employee's address
    Then A TODO event is created
    And The TODO event contains the correct error address


Verify that there will be no TODO when an employee changes civil state to a correct value
    [Documentation]    Verify that no TODO is created when an employee changes their civil state to a correct value.
    [Tags]  C_5837  TODO   EmployerEmployeeService
    Given I have a created an employee
    When I change the employee's civil state to an incorrect value
    Then A TODO event is created
    And The TODO event contains the correct error civil state

Verify that there will be a TODO when there is an invalid involuntary part time
    [Documentation]    Verify that a TODO is created when there is an invalid involuntary part time.
    [Tags]  C_5838  TODO   EmployerEmployeeService
    Given I have a created an employee
    When I create an invalid involuntary part time for the employee
    Then A TODO event is created
    And The TODO event contains the correct error involuntary part time

Verify that there will be a TODO when there is an fiscal volunteerism amount validation
    [Documentation]    Verify that a TODO is created when there is an fiscal volunteerism amount validation.
    [Tags]  C_5839   TODO   EmployerEmployeeService
    Given I have a created an employee
    When I create an invalid fiscal volunteerism amount for the employee
    Then A TODO event is created
    And The TODO event contains the correct error fiscal volunteerism amount

Verify that there will be a TODO when an employee changes regions to an incorrect region
    Skip   Feature flag disabled
    [Documentation]    Verify that a TODO is created when an employee changes their region to an incorrect region.
    [Tags]   C_5840  TODO   EmployerEmployeeService
    Given I have a created an employee
    When I change the employee's region to an incorrect region
    Then A TODO event is created
    And The TODO event contains the correct error region

Verify that there will be a TODO per error when multiple errors are present
    [Documentation]    Verify that multiple TODOs are created when multiple errors are present.
    [Tags]   C_5841   TODO   EmployerEmployeeService
    Given I have a created an employee
    When There are multiple errors for the employee
    Then A TODO event is created
    And The TODO event contains the correct error address

*** Keywords ***
I have a created an employee
    ${c}=    Create Basic Person   client=${client}
    Set Suite Variable    ${person}   ${c}[1]
    Set Suite Variable    ${factory}  ${c}[0]
    Set Suite Variable    ${company}  ${c}[2]

I change the employee's address
    ${r}=  Set Incorrect Address For Employee   client=${client}   person_ess_ref=${person["person_ess_reference"]}
    Should Be Equal As Integers  ${r.status}   204

I change the employee's civil state to an incorrect value
    ${r}=  Set Incorrect Civil State For Employee   client=${client}   person_ess_ref=${person["person_ess_reference"]}
    Should Be Equal As Integers  ${r.status}   204

I create an invalid involuntary part time for the employee
    ${r}=  Set Incorrect Involuntary Part Time For Employee   client=${client}   person_ess_ref=${person["person_ess_reference"]}
    Should Be Equal As Integers  ${r.status}   204

I create an invalid fiscal volunteerism amount for the employee
    ${r}=  Set Incorrect Fiscal Volunteerism Amount For Employee  client=${client}   person_ess_ref=${person["person_ess_reference"]}
    Should Be Equal As Integers  ${r.status}   204

I change the employee's region to an incorrect region
    ${r}=  Set Incorrect Region For Employee   client=${client}   person_ess_ref=${person["person_ess_reference"]}
    Should Be Equal As Integers  ${r.status}   204

There are multiple errors for the employee
    ${r}=  Set Multiple Errors For Employee   client=${client}   person_ess_ref=${person["person_ess_reference"]}
    Should Be Equal As Integers  ${r.status}   204

A TODO event is created
    ${event}=   Get Todo Event For Company  client=${client}   company_id=${company}[company_id]
    Log List   ${event}
    Should not be empty   ${event}  msg=TODO event not found for the person
    Set Suite Variable   ${events}   ${event}

The TODO event contains the correct error ${error_to_check}
    ${event}=  Find Todo Event For Company  todo_events=${events}   company_ess_reference=${company}[company_ess_reference]   error_to_check=${error_to_check}
    Should Not Be Empty   ${event}  msg=TODO event with the expected error ${error_to_check} not found
    Log Dictionary   ${event}