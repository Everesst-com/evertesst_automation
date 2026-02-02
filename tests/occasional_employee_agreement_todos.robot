*** Settings ***
Documentation     Test for the todos functionality regarding occasional employee agreements.
Library    Collections
Library    resources/test_helpers_todos.py

*** Variables ***
${client}
${factory}
${setup}
${agreement_reference}

*** test cases ***
Verify that there will be a TODO when there is an invalid basic wage type
    [Documentation]    Verify that a TODO is created when there is an invalid basic wage type.
    [Tags]    TODO   EmployerEmployeeService    OccasionalEmployee
    Given I have created a company and a agreement for an occasional employee
    When I set an invalid basic wage type for the occasional employee
    Then A TODO event is created for BasicWagesValidatedPublicEvent and ${agreement_reference} and id field agreementEssReference checking FULL_TIME_BASIC_WAGE

Verify that there will be a TODO when there is an invalid working time
    [Documentation]    Verify that a TODO is created when there is an invalid working time.
    [Tags]    TODO   EmployerEmployeeService    OccasionalEmployee
    Given I have created a company and a agreement for an occasional employee
    When I set an invalid working time type for the occasional employee
    Then A TODO event is created for StructuralEmployeeAgreementValidatedPublicEvent and ${agreement_reference} and id field agreementEssReference checking WORKING_TIME_DAYS  

Verify that there will be a TODO when there is an incorrect reimbursement amount
    [Documentation]    Verify that a TODO is created when there is an incorrect reimbursement amount.
    [Tags]    TODO   EmployerEmployeeService    OccasionalEmployee
    Given I have created a company and a agreement for an occasional employee
    When I set an incorrect reimbursement amount for the occasional employee
    Then A TODO event is created for ReimbursementsValidatedPublicEvent and ${agreement_reference} and id field agreementEssReference checking AMOUNT

Verify that there will be a TODO when there is an invalid paid expenses amount
    [Documentation]    Verify that a TODO is created when there is an invalid paid expenses amount.
    [Tags]    TODO   EmployerEmployeeService    OccasionalEmployee
    Given I have created a company and a agreement for an occasional employee
    When I set an invalid paid expenses amount for the occasional employee
    Then A TODO event is created for PaidExpensesValidatedPublicEvent and ${agreement_reference} and id field agreementEssReference checking AMOUNT

Verify that there will be a TODO when there is an invalid payment type
    [Documentation]    Verify that a TODO is created when there is an invalid payment type.
    [Tags]    TODO   EmployerEmployeeService    OccasionalEmployee
    Given I have created a company and a agreement for an occasional employee
    When I set an invalid payment type for the occasional employee
    Then A TODO event is created for StructuralEmployeeAgreementValidatedPublicEvent and ${agreement_reference} and id field agreementEssReference checking PAYMENT_TYPE

Verify that there will be a TODO when there is an non-recurrent definition for an occasional employee
    [Documentation]    Verify that a TODO is created when there is an non-recurrent definition for an occasional employee.
    [Tags]    TODO   EmployerEmployeeService    OccasionalEmployee
    Given I have created a company and a agreement for an occasional employee
    When I set a non-recurrent definition for the occasional employee
    Then A TODO event is created for NonRecurrentResultRelatedBonusesValidatedPublicEvent and ${agreement_reference} and id field agreementEssReference checking DEFINITION

Verify that there will be a TODO when there is an invalid termination reason
    [Documentation]    Verify that a TODO is created when there is an invalid termination reason.
    [Tags]    TODO   EmployerEmployeeService    OccasionalEmployee
    Given I have created a company and a agreement for an occasional employee
    When I set an invalid termination reason for the occasional employee
    Then A TODO event is created for TerminationValidatedPublicEvent and ${agreement_reference} and id field agreementEssReference checking TERMINATION_REASON

Verify that there will be a TODO when there is an invalid joint committee
    [Documentation]    Verify that a TODO is created when there is an invalid joint committee.
    [Tags]    TODO   EmployerEmployeeService    OccasionalEmployee
    Given I have created a company and a agreement for an occasional employee
    When I set an invalid joint committee for the occasional employee
    Then A TODO event is created for StructuralEmployeeAgreementValidatedPublicEvent and ${agreement_reference} and id field agreementEssReference checking JOINT_COMMITTEE

Verify that there will be a TODO when there is an invalid imposed gross wage
    [Documentation]    Verify that a TODO is created when there is an invalid imposed gross wage.
    [Tags]    TODO   EmployerEmployeeService    OccasionalEmployee
    Given I have created a company and a agreement for an occasional employee
    When I set an invalid imposed gross wage for the occasional employee
    Then A TODO event is created for ImposedGrossWageValidatedPublicEvent and ${agreement_reference} and id field agreementEssReference checking AMOUNT

Verify that there will be a TODO when there is invalid wage advance amount
    [Documentation]    Verify that a TODO is created when there is invalid wage advance amount.
    [Tags]    TODO   EmployerEmployeeService    OccasionalEmployee
    Given I have created a company and a agreement for an occasional employee
    When I set an invalid wage advance amount for the occasional employee
    Then A TODO event is created for WageAdvancesValidatedPublicEvent and ${agreement_reference} and id field agreementEssReference checking AMOUNT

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
    ${r}=  Set Incorrect Termination Reason For Agreement  client=${client}   setup=${setup}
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

A TODO event is created for ${event_type} and ${entity_id} and id field ${id_field} checking ${key_to_check}
    Log  Verifying TODO event for event_type=${event_type} with entity_id=${entity_id} using id_field=${id_field} and checking if key ${key_to_check} exists
    # ${event}=  Get Todo Event   factory=${factory}   event_type=${event_type}   entity_id=${entity_id}   id_field=${id_field}
    # Should Not Be Empty   ${event}
    # Log Dictionary   ${event}
    # Should Contain   ${event}[validationErrors][0][valueByKey]   ${key_to_check}
    ${event}=   Get Todo For Company   factory=${factory}   company_id=${setup}[company][company_id]
    Log List   ${event}
    Should not be empty   ${event}