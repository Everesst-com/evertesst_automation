*** Settings ***
Documentation     Test for the todos functionality regarding occasional employee agreements.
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
${factory}
${setup}
${agreement_reference}
${events}

*** test cases ***
Verify that there will be a TODO when there is an invalid basic wage type
    [Documentation]    Verify that a TODO is created when there is an invalid basic wage type.
    [Tags]  C_5820  TODO  OccasionalEmployee  Pulsar   BasicWagesValidatedPublicEvent
    Given I have created a company and a agreement for an occasional employee
    When I set an invalid basic wage type for the occasional employee
    Then A TODO event is created
    And The TODO event contains the correct error basic wage type
    And The pulsar TODO event is created for BasicWagesValidatedPublicEvent and ${agreement_reference} checking FULL_TIME_BASIC_WAGE

Verify that there will be a TODO when there is an invalid working time
    [Documentation]    Verify that a TODO is created when there is an invalid working time.
    [Tags]  C_5821   TODO   OccasionalEmployee  Pulsar  Regression   OccasionalEmployeeAgreementValidatedPublicEvent
    Given I have created a company and a agreement for an occasional employee
    When I set an invalid working time type for the occasional employee
    Then A TODO event is created
    And The TODO event contains the correct error working time type
    And The pulsar TODO event is created for OccasionalEmployeeAgreementValidatedPublicEvent and ${agreement_reference} checking WORKING_TIME_DAYS

Verify that there will be a TODO when there is an incorrect reimbursement amount
    [Documentation]    Verify that a TODO is created when there is an incorrect reimbursement amount.
    [Tags]  C_5822   TODO   OccasionalEmployee  Pulsar  ReimbursementsValidatedPublicEvent
    Given I have created a company and a agreement for an occasional employee
    When I set an incorrect reimbursement amount for the occasional employee
    Then A TODO event is created
    And The TODO event contains the correct error reimbursement amount
    And The pulsar TODO event is created for ReimbursementsValidatedPublicEvent and ${agreement_reference} checking AMOUNT
Verify that there will be a TODO when there is an invalid paid expenses amount
    [Documentation]    Verify that a TODO is created when there is an invalid paid expenses amount.
    [Tags]  C_5823   TODO   OccasionalEmployee  Pulsar  PaidExpensesValidatedPublicEvent
    Given I have created a company and a agreement for an occasional employee
    When I set an invalid paid expenses amount for the occasional employee
    Then A TODO event is created
    And The TODO event contains the correct error paid expenses amount
    And The pulsar TODO event is created for PaidExpensesValidatedPublicEvent and ${agreement_reference} checking AMOUNT

Verify that there will be a TODO when there is an invalid payment type
    [Documentation]    Verify that a TODO is created when there is an invalid payment type.
    [Tags]  C_5824   TODO   OccasionalEmployee  Pulsar  OccasionalEmployeeAgreementValidatedPublicEvent
    Given I have created a company and a agreement for an occasional employee
    When I set an invalid payment type for the occasional employee
    Then A TODO event is created
    And The TODO event contains the correct error payment type
    And The pulsar TODO event is created for OccasionalEmployeeAgreementValidatedPublicEvent and ${agreement_reference} checking PAYMENT_TYPE

Verify that there will be a TODO when there is an non-recurrent definition for an occasional employee
    [Documentation]    Verify that a TODO is created when there is an non-recurrent definition for an occasional employee.
    [Tags]  C_5825   TODO   OccasionalEmployee  Pulsar  NonRecurrentResultRelatedBonusesValidatedPublicEvent
    Given I have created a company and a agreement for an occasional employee
    When I set a non-recurrent definition for the occasional employee
    Then A TODO event is created
    And The TODO event contains the correct error non-recurrent definition
    And The pulsar TODO event is created for NonRecurrentResultRelatedBonusesValidatedPublicEvent and ${agreement_reference} checking DEFINITION

Verify that there will be a TODO when there is an invalid termination reason
    Skip  msg="Currently not possible"
    [Documentation]    Verify that a TODO is created when there is an invalid termination reason.
    [Tags]  C_5826   TODO   OccasionalEmployee
    Given I have created a company and a agreement for an occasional employee
    When I set an invalid termination reason for the occasional employee
    Then A TODO event is created
    And The TODO event contains the correct error termination reason

Verify that there will be a TODO when there is an invalid joint committee
    Skip  msg="Changed to input validation, currently not possible to create TODO"
    [Documentation]    Verify that a TODO is created when there is an invalid joint committee.
    [Tags]  C_5827   TODO   OccasionalEmployee
    Given I have created a company and a agreement for an occasional employee
    When I set an invalid joint committee for the occasional employee
    Then A TODO event is created
    And The TODO event contains the correct error invalid joint committee

Verify that there will be a TODO when there is an invalid imposed gross wage
    [Documentation]    Verify that a TODO is created when there is an invalid imposed gross wage.
    [Tags]  C_5828   TODO   OccasionalEmployee  Pulsar  ImposedGrossWageElementsValidatedPublicEvent
    Given I have created a company and a agreement for an occasional employee
    When I set an invalid imposed gross wage for the occasional employee
    Then A TODO event is created
    And The TODO event contains the correct error imposed gros wage
    And The pulsar TODO event is created for ImposedGrossWageElementsValidatedPublicEvent and ${agreement_reference} checking CODE

Verify that there will be a TODO when there is invalid wage advance amount
    [Documentation]    Verify that a TODO is created when there is invalid wage advance amount.
    [Tags]  C_5829   TODO   OccasionalEmployee  Pulsar  ImposedWageAdvancesValidatedPublicEvent
    Given I have created a company and a agreement for an occasional employee
    When I set an invalid wage advance amount for the occasional employee
    Then A TODO event is created
    And The TODO event contains the correct error wage advance amount
    And The pulsar TODO event is created for ImposedWageAdvancesValidatedPublicEvent and ${agreement_reference} checking AMOUNT

Verify that a TODO event is created when there are stock options for an occasional employee
    [Documentation]    Verify that a TODO is created when there are stock options for an occasional employee.
    [Tags]  C_5830  TODO   OccasionalEmployee  Pulsar  FinancialProductsValidatedPublicEvent
    Given I have created a company and a agreement for an occasional employee
    When I set stock options for the occasional employee
    Then A TODO event is created
    And The TODO event contains the correct error stock options
    And The pulsar TODO event is created for FinancialProductsValidatedPublicEvent and ${agreement_reference} checking STOCK_OPTION_VALUATED_PERCENTAGE

Verify that a TODO event is created when there is an invalid distance configuration
    [Documentation]    Verify that a TODO is created when there is an invalid distance configuration.
    [Tags]  C_5831   TODO   OccasionalEmployee  Pulsar  CommutesValidatedPublicEvent
    Given I have created a company and a agreement for an occasional employee
    When I set an invalid distance configuration for the occasional employee
    Then A TODO event is created
    And The TODO event contains the correct error distance configuration
    And The pulsar TODO event is created for CommutesValidatedPublicEvent and ${agreement_reference} checking DISTANCE

Verify that a TODO event is created for an incorrect bicycle allowance configuration
    [Documentation]    Verify that a TODO is created when there is an incorrect bicycle allowance configuration.
    [Tags]  C_5832   TODO   OccasionalEmployee   Pulsar  BicycleAllowancesValidatedPublicEvent
    Given I have created a company and a agreement for an occasional employee
    When I set an incorrect bicycle allowance configuration for the occasional employee
    Then A TODO event is created
    And The TODO event contains the correct error bicycle allowance configuration
    And The pulsar TODO event is created for BicycleAllowancesValidatedPublicEvent and ${agreement_reference} checking DISTANCE

Verify that a TODO event is created for an incorrect fiscal exemption configuration
    Skip  msg="Feature flagged"
    [Documentation]    Verify that a TODO is created when there is an incorrect fiscal exemption configuration.
    [Tags]  C_5833   TODO   OccasionalEmployee
    Given I have created a company and a agreement for an occasional employee
    When I set an incorrect fiscal exemption configuration for the occasional employee
    Then A TODO event is created
    And The TODO event contains the correct error fiscal exemption configuration

Verify that a TODO event is created for an incorrect work time element configuration
    [Documentation]    Verify that a TODO is created when there is an incorrect work time element configuration.
    [Tags]  C_5834   TODO   OccasionalEmployee  Pulsar   CalendarValidatedPublicEvent
    Given I have created a company and a agreement for an occasional employee
    When I set an incorrect work time element configuration for the occasional employee
    Then A TODO event is created
    And The TODO event contains the correct error work time element configuration
    And The pulsar TODO event is created for CalendarValidatedPublicEvent and ${agreement_reference} checking WORK_TIME_ELEMENT_CODE

Verify that a TODO event is created when there is an invalid seniority date configuration
    [Documentation]    Verify that a TODO is created when there is an invalid seniority date configuration.
    [Tags]  C_5835   TODO   OccasionalEmployee  Pulsar  FictitiousSeniorityDatesValidatedPublicEvent
    Given I have created a company and a agreement for an occasional employee
    When I set an invalid seniority date configuration for the occasional employee
    Then A TODO event is created
    And The TODO event contains the correct error seniority date configuration
    And The pulsar TODO event is created for FictitiousSeniorityDatesValidatedPublicEvent and ${agreement_reference} checking DATE

*** Keywords ***
Pulsar cleanup
    ${pulsar_client}=  Open Pulsar Client  allow_log=True
    Clean up  env=${ENV}  pulsar_client=${pulsar_client}
    ${pulsar_client}=  Open Pulsar Client
    Set Suite Variable  ${pulsar_client}  ${pulsar_client}

I have created a company and a agreement for an occasional employee
    ${c}=  Create Basic Agreement Setup  client=${client}   is_flexi=True
    Set Suite Variable    ${setup}   ${c}[1]
    Set Suite Variable    ${factory}  ${c}[0]
    Log Dictionary   ${setup}[company]
    Log Dictionary   ${setup}[person]
    Log Dictionary   ${setup}[agreement]
    Set Suite Variable    ${agreement_reference}   ${setup}[agreement][agreement_ess_reference]

I set an invalid basic wage type for the occasional employee
    ${r}=  Set Incorrect Basic Wage For Agreement  client=${client}   setup=${setup}  basic_wage=-1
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
    Set Suite Variable   ${events}   ${event}

The TODO event contains the correct error ${error_to_check}
    ${event}=  Find Todo Event For Company  todo_events=${events}   company_ess_reference=${setup}[company][company_ess_reference]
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