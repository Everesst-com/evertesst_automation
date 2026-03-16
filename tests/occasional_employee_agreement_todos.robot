*** Settings ***
Documentation     Test for the todos functionality regarding occasional employee agreements.
Library    Collections
Library    resources/test_helpers_todos.py
Library    resources/test_helpers_events.py

*** Variables ***
${client}
${factory}
${setup}
${agreement_reference}

*** test cases ***
Verify that there will be a TODO when there is an invalid basic wage type
    [Documentation]    Verify that a TODO is created when there is an invalid basic wage type.
    [Tags]  C_5820  TODO   EmployerEmployeeService    OccasionalEmployee
    Given I have created a company and a agreement for an occasional employee
    When I set an invalid basic wage type for the occasional employee
    Then A TODO event is created

Verify that there will be a TODO when there is an invalid working time
    [Documentation]    Verify that a TODO is created when there is an invalid working time.
    [Tags]  C_5821   TODO   EmployerEmployeeService    OccasionalEmployee
    Given I have created a company and a agreement for an occasional employee
    When I set an invalid working time type for the occasional employee
    Then A TODO event is created

Verify that there will be a TODO when there is an incorrect reimbursement amount
    [Documentation]    Verify that a TODO is created when there is an incorrect reimbursement amount.
    [Tags]  C_5822   TODO   EmployerEmployeeService    OccasionalEmployee
    Given I have created a company and a agreement for an occasional employee
    When I set an incorrect reimbursement amount for the occasional employee
    Then A TODO event is created

Verify that there will be a TODO when there is an invalid paid expenses amount
    [Documentation]    Verify that a TODO is created when there is an invalid paid expenses amount.
    [Tags]  C_5823   TODO   EmployerEmployeeService    OccasionalEmployee
    Given I have created a company and a agreement for an occasional employee
    When I set an invalid paid expenses amount for the occasional employee
    Then A TODO event is created

Verify that there will be a TODO when there is an invalid payment type
    [Documentation]    Verify that a TODO is created when there is an invalid payment type.
    [Tags]  C_5824   TODO   EmployerEmployeeService    OccasionalEmployee
    Given I have created a company and a agreement for an occasional employee
    When I set an invalid payment type for the occasional employee
    Then A TODO event is created

Verify that there will be a TODO when there is an non-recurrent definition for an occasional employee
    [Documentation]    Verify that a TODO is created when there is an non-recurrent definition for an occasional employee.
    [Tags]  C_5825   TODO   EmployerEmployeeService    OccasionalEmployee
    Given I have created a company and a agreement for an occasional employee
    When I set a non-recurrent definition for the occasional employee
    Then A TODO event is created

Verify that there will be a TODO when there is an invalid termination reason
    Skip  msg="Currently not possible"
    [Documentation]    Verify that a TODO is created when there is an invalid termination reason.
    [Tags]  C_5826   TODO   EmployerEmployeeService    OccasionalEmployee
    Given I have created a company and a agreement for an occasional employee
    When I set an invalid termination reason for the occasional employee
    Then A TODO event is created

Verify that there will be a TODO when there is an invalid joint committee
    Skip  msg="Changed to input validation, currently not possible to create TODO"
    [Documentation]    Verify that a TODO is created when there is an invalid joint committee.
    [Tags]  C_5827   TODO   EmployerEmployeeService    OccasionalEmployee
    Given I have created a company and a agreement for an occasional employee
    When I set an invalid joint committee for the occasional employee
    Then A TODO event is created

Verify that there will be a TODO when there is an invalid imposed gross wage
    [Documentation]    Verify that a TODO is created when there is an invalid imposed gross wage.
    [Tags]  C_5828   TODO   EmployerEmployeeService    OccasionalEmployee
    Given I have created a company and a agreement for an occasional employee
    When I set an invalid imposed gross wage for the occasional employee
    Then A TODO event is created

Verify that there will be a TODO when there is invalid wage advance amount
    [Documentation]    Verify that a TODO is created when there is invalid wage advance amount.
    [Tags]  C_5829   TODO   EmployerEmployeeService    OccasionalEmployee
    Given I have created a company and a agreement for an occasional employee
    When I set an invalid wage advance amount for the occasional employee
    Then A TODO event is created

Verify that a TODO event is created when there are stock options for an occasional employee
    [Documentation]    Verify that a TODO is created when there are stock options for an occasional employee.
    [Tags]  C_5830  TODO   EmployerEmployeeService    OccasionalEmployee
    Given I have created a company and a agreement for an occasional employee
    When I set stock options for the occasional employee
    Then A TODO event is created

Verify that a TODO event is created when there is an invalid distance configuration
    [Documentation]    Verify that a TODO is created when there is an invalid distance configuration.
    [Tags]  C_5831   TODO   EmployerEmployeeService    OccasionalEmployee
    Given I have created a company and a agreement for an occasional employee
    When I set an invalid distance configuration for the occasional employee
    Then A TODO event is created

Verify that a TODO event is created for an incorrect bicycle allowance configuration
    [Documentation]    Verify that a TODO is created when there is an incorrect bicycle allowance configuration.
    [Tags]  C_5832   TODO   EmployerEmployeeService    OccasionalEmployee
    Given I have created a company and a agreement for an occasional employee
    When I set an incorrect bicycle allowance configuration for the occasional employee
    Then A TODO event is created

Verify that a TODO event is created for an incorrect fiscal exemption configuration
    Skip  msg="Feature flagged"
    [Documentation]    Verify that a TODO is created when there is an incorrect fiscal exemption configuration.
    [Tags]  C_5833   TODO   EmployerEmployeeService    OccasionalEmployee
    Given I have created a company and a agreement for an occasional employee
    When I set an incorrect fiscal exemption configuration for the occasional employee
    Then A TODO event is created

Verify that a TODO event is created for an incorrect work time element configuration
    [Documentation]    Verify that a TODO is created when there is an incorrect work time element configuration.
    [Tags]  C_5834   TODO   EmployerEmployeeService    OccasionalEmployee
    Given I have created a company and a agreement for an occasional employee
    When I set an incorrect work time element configuration for the occasional employee
    Then A TODO event is created

Verify that a TODO event is created when there is an invalid seniority date configuration
    [Documentation]    Verify that a TODO is created when there is an invalid seniority date configuration.
    [Tags]  C_5835   TODO   EmployerEmployeeService    OccasionalEmployee
    Given I have created a company and a agreement for an occasional employee
    When I set an invalid seniority date configuration for the occasional employee
    Then A TODO event is created

*** Keywords ***
I have created a company and a agreement for an occasional employee
    ${c}=  Create Basic Agreement Setup  client=${client}   is_flexi=True
    Set Suite Variable    ${setup}   ${c}[1]
    Set Suite Variable    ${factory}  ${c}[0]
    Log Dictionary   ${setup}[company]
    Log Dictionary   ${setup}[person]
    Log Dictionary   ${setup}[agreement]
    Set Suite Variable    ${agreement_reference}   ${setup}[agreement][agreement_ess_reference]

I set an invalid basic wage type for the occasional employee
    ${r}=  Set Incorrect Basic Wage For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204 

I set an invalid working time type for the occasional employee
    ${r}=  Set Incorrect Working Times For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set an incorrect reimbursement amount for the occasional employee
    ${r}=  Set Incorrect Reimbursement Amount For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set an invalid paid expenses amount for the occasional employee
    ${r}=  Set Incorrect Paid Expenses Amount For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set an invalid payment type for the occasional employee
    ${r}=  Set Incorrect Payment Type For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set a non-recurrent definition for the occasional employee
    ${r}=  Set Non Recurrent Definition For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set an invalid termination reason for the occasional employee
    ${r}=  Set Incorrect Termination Reason For Occasional Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set an invalid joint committee for the occasional employee
    ${r}=  Set Incorrect Joint Committee For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set an invalid imposed gross wage for the occasional employee
    ${r}=  Set Incorrect Imposed Gross Wage For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set an invalid wage advance amount for the occasional employee
    ${r}=  Set Incorrect Imposed Wage Amount For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set stock options for the occasional employee
    ${event}=  Set Incorrect Stock Options For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${event.status}   204

I set an invalid distance configuration for the occasional employee
    ${event}=   Set Incorrect Distance Configuration For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${event.status}   204

I set an incorrect bicycle allowance configuration for the occasional employee
    ${event}=  Set Incorrect Bicycle Allowance Configuration For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${event.status}   204

I set an incorrect fiscal exemption configuration for the occasional employee
    ${event}=  Set Incorrect Fiscal Exemption Configuration For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${event.status}   204

I set an incorrect work time element configuration for the occasional employee
    ${event}=   Set Incorrect Work Time Element Configuration For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${event.status}   204

I set an invalid seniority date configuration for the occasional employee
    ${event}=   Set Incorrect Seniority Date For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${event.status}   204

A TODO event is created
    ${event}=   Get Todo event For Company   client=${client}   company_id=${setup}[company][company_id]
    Log List   ${event}
    Should not be empty   ${event}  msg=TODO event not found for the company

A TODO event is created for ${event_type} and ${entity_id} and id field ${id_field} checking ${key_to_check}
    Log  Verifying TODO event for event_type=${event_type} with entity_id=${entity_id} using id_field=${id_field} and checking if key ${key_to_check} exists
    # ${event}=  Get Todo Event   factory=${factory}   event_type=${event_type}   entity_id=${entity_id}   id_field=${id_field}
    # Should Not Be Empty   ${event}
    # Log Dictionary   ${event}
    # Should Contain   ${event}[validationErrors][0][valueByKey]   ${key_to_check}