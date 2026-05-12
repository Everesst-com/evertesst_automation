*** Settings ***
Documentation     Test suite for verifying TODO events are created for structural employee agreement configurations.
Library    Collections
Library    resources/test_helpers_todos.py
Library    resources/test_helpers_events.py
Library    utils/json_helpers.py
Library    api/pulsar/pulsar_cleanup.py
Library    api/pulsar/pulsar_client.py

*** Variables ***
${client}
${ENV}
${factory}
${setup}
${agreement_reference}
${events}

*** Test Cases ***
Verify that a TODO is created when there is an invalid wage element in a structural employee agreement
    [Documentation]    Verify that a TODO is created when there is an invalid wage element in a structural employee agreement.
    [Tags]  C_5845   TODO   EmployerEmployeeService    StructuralEmployee  Pulsar
    [Setup]
    Pulsar cleanup
    Given I have created a company and a agreement for a structural employee
    When I set an invalid wage element for the structural employee agreement
    Then A TODO event is created
    And The TODO event contains the correct error full_time_basic_wage
    And The pulsar TODO event is created for BasicWagesValidatedPublicEvent and ${agreement_reference} checking FULL_TIME_BASIC_WAGE

Verify that a TODO is created when there is an invalid working time configuration in a structural employee agreement
    [Documentation]    Verify that a TODO is created when there is an invalid working time configuration in a structural employee agreement.
    [Tags]  C_5846   TODO   EmployerEmployeeService    StructuralEmployee  Pulsar
    [Setup]
    Pulsar cleanup
    Given I have created a company and a agreement for a structural employee
    When I set an invalid working time configuration for the structural employee agreement
    Then A TODO event is created
    And The TODO event contains the correct error working_time_configuration
    And The pulsar TODO event is created for StructuralEmployeeAgreementValidatedPublicEvent and ${agreement_reference} checking WORKING_TIME_DAYS

Verify that a TODO is created when there is an invalid target group deduction configuration in a structural employee agreement
    [Documentation]    Verify that a TODO is created when there is an invalid target group deduction configuration in a structural employee agreement.
    [Tags]  C_5847   TODO   EmployerEmployeeService    StructuralEmployee  Pulsar
    [Setup]
    Pulsar cleanup
    Given I have created a company and a agreement for a structural employee
    When I set an incorrect target group deduction for the structural employee agreement
    Then A TODO event is created
    And The TODO event contains the correct error target_group_deduction_configuration
    And The pulsar TODO event is created for EmploymentTargetGroupDeductionsValidatedPublicEvent and ${agreement_reference} checking NO_RECENT_SUSTAINABLE_WORK_EXPERIENCE_FLANDERS_START_DATE

Verify that a TODO is created when there is an invalid reimbursement amount in a structural employee agreement
    [Documentation]    Verify that a TODO is created when there is an invalid reimbursement amount in a structural employee agreement.
    [Tags]  C_5848   TODO   EmployerEmployeeService    StructuralEmployee  Pulsar
    [Setup]
    Pulsar cleanup
    Given I have created a company and a agreement for a structural employee
    When I set an incorrect reimbursement amount for the structural employee agreement
    Then A TODO event is created
    And The TODO event contains the correct error reimbursement_amount
    And The pulsar TODO event is created for ReimbursementsValidatedPublicEvent and ${agreement_reference} checking AMOUNT

Verify that a TODO is created when there is an invalid paid expense amount in a structural employee agreement
    [Documentation]    Verify that a TODO is created when there is an invalid paid expense amount in a structural employee agreement.
    [Tags]  C_5849   TODO   EmployerEmployeeService    StructuralEmployee  Pulsar
    [Setup]
    Pulsar cleanup
    Given I have created a company and a agreement for a structural employee
    When I set an incorrect paid expense amount for the structural employee agreement
    Then A TODO event is created
    And The TODO event contains the correct error paid_expense_amount
    And The pulsar TODO event is created for PaidExpensesValidatedPublicEvent and ${agreement_reference} checking AMOUNT

Verify that a TODO is created when there is an invalid payment configuration in a structural employee agreement
    [Documentation]    Verify that a TODO is created when there is an invalid payment configuration in a structural employee agreement.
    [Tags]  C_5850   TODO   EmployerEmployeeService    StructuralEmployee  Pulsar
    [Setup]
    Pulsar cleanup
    Given I have created a company and a agreement for a structural employee
    When I set an incorrect paymentType configuration for the structural employee agreement
    Then A TODO event is created
    And The TODO event contains the correct error paymentType_configuration
    And The pulsar TODO event is created for StructuralEmployeeAgreementValidatedPublicEvent and ${agreement_reference} checking PAYMENT_TYPE

Verify that a TODO is created when there is an invalid Bonus definition in a structural employee agreement
    [Documentation]    Verify that a TODO is created when there is an invalid Bonus definition in a structural employee agreement.
    [Tags]  C_5851   TODO   EmployerEmployeeService    StructuralEmployee  Pulsar
    [Setup]
    Pulsar cleanup
    Given I have created a company and a agreement for a structural employee
    When I set an incorrect Bonus definition for the structural employee agreement
    Then A TODO event is created
    And The TODO event contains the correct error bonus_definition
    And The pulsar TODO event is created for NonRecurrentResultRelatedBonusesValidatedPublicEvent and ${agreement_reference} checking DEFINITION

Verify that a TODO is created when there is an invalid termination reason
    [Documentation]    Verify that a TODO is created when there is an invalid termination reason in a structural employee agreement.
    [Tags]  C_5852   TODO   EmployerEmployeeService    StructuralEmployee  Pulsar
    [Setup]
    Pulsar cleanup
    Given I have created a company and a agreement for a structural employee
    When I set an incorrect termination reason for the structural employee agreement
    Then A TODO event is created
    And The TODO event contains the correct error error_to_check
    And The pulsar TODO event is created for StructuralEmployeeAgreementValidatedPublicEvent and ${agreement_reference} checking TERMINATION_REASON

Verify that a TODO is created when there is an invalid joint committee
    Skip  msg=Not yet supported
    [Documentation]    Verify that a TODO is created when there is an invalid joint committee in a structural employee agreement.
    [Tags]  C_5853   TODO   EmployerEmployeeService    StructuralEmployee  Pulsar
    Given I have created a company and a agreement for a structural employee
    When I set an incorrect joint committee for the structural employee agreement
    Then A TODO event is created
    And The TODO event contains the correct error incorrect_joint_committee

Verify that a TODO is created when there is an invalid gross wage element code in a structural employee agreement
    [Documentation]    Verify that a TODO is created when there is an invalid gross wage element code in a structural employee agreement.
    [Tags]  C_5854   TODO   EmployerEmployeeService    StructuralEmployee  Regression  Pulsar
    [Setup]
    Pulsar cleanup
    Given I have created a company and a agreement for a structural employee
    When I set an incorrect gross wage element code for the structural employee agreement
    Then A TODO event is created
    And The TODO event contains the correct error incorrect_gross_wage_element_code
    And The pulsar TODO event is created for ImposedGrossWageElementsValidatedPublicEvent and ${agreement_reference} checking CODE

Verify that a TODO is created when there is an incorrect wage advance amount in a structural employee agreement
    [Documentation]    Verify that a TODO is created when there is an incorrect wage advance amount in a structural employee agreement.
    [Tags]  C_5855   TODO   EmployerEmployeeService    StructuralEmployee  Pulsar
    [Setup]
    Pulsar cleanup
    Given I have created a company and a agreement for a structural employee
    When I set an incorrect wage advance amount for the structural employee agreement
    Then A TODO event is created
    And The TODO event contains the correct error incorrect_wage_advance_amount
    And The pulsar TODO event is created for ImposedWageAdvancesValidatedPublicEvent and ${agreement_reference} checking AMOUNT

Verify that a TODO is created when there is an incorrect stock option value in a structural employee agreement
    [Documentation]    Verify that a TODO is created when there is an incorrect stock option value in a structural employee agreement.
    [Tags]   C_5856   TODO   EmployerEmployeeService    StructuralEmployee  Regression  Pulsar
    [Setup]
    Pulsar cleanup
    Given I have created a company and a agreement for a structural employee
    When I set an incorrect stock option value for the structural employee agreement
    Then A TODO event is created
    And The TODO event contains the correct error incorrect_stock_option_value
    And The pulsar TODO event is created for FinancialProductsValidatedPublicEvent and ${agreement_reference} checking STOCK_OPTION_VALUE

Verify that a TODO is created when there is an incorrect commute distance for a structural employee agreement
    [Documentation]    Verify that a TODO is created when there is an incorrect commute distance for a structural employee agreement.
    [Tags]  C_5857   TODO   EmployerEmployeeService    StructuralEmployee  Regression  Pulsar
    [Setup]
    Pulsar cleanup
    Given I have created a company and a agreement for a structural employee
    When I set an incorrect commute distance for the structural employee agreement
    Then A TODO event is created
    And The TODO event contains the correct error incorrect_commute_distance
    And The pulsar TODO event is created for CommutesValidatedPublicEvent and ${agreement_reference} checking DISTANCE

Verify that a TODO is created when there is an incorrect bicycle allowance distance for a structural employee agreement
    [Documentation]    Verify that a TODO is created when there is an incorrect bicycle allowance distance for a structural employee agreement.
    [Tags]  C_5858   TODO   EmployerEmployeeService    StructuralEmployee  Regression  Pulsar
    [Setup]
    Pulsar cleanup
    Given I have created a company and a agreement for a structural employee
    When I set an incorrect bicycle allowance distance for the structural employee agreement
    Then A TODO event is created
    And The TODO event contains the correct error incorrect_bicycle_allowance_distance
    And The pulsar TODO event is created for BicycleAllowancesValidatedPublicEvent and ${agreement_reference} checking DISTANCE

Verify that a TODO is created when there is an incorrect allowance type for a structural employee agreement
    [Documentation]    Verify that a TODO is created when there is an incorrect allowance type for a structural employee agreement.
    [Tags]  C_5859   TODO   EmployerEmployeeService    StructuralEmployee  Pulsar
    [Setup]
    Pulsar cleanup
    Given I have created a company and a agreement for a structural employee
    When I set an incorrect allowance type for the structural employee agreement
    Then A TODO event is created
    And The TODO event contains the correct error incorrect_allowance_type
    And The pulsar TODO event is created for ActivationAllowanceValidatedPublicEvent and ${agreement_reference} checking TYPE

Verify that a TODO is created when there is an incorrect fiscal scientific exemption type for a structural employee agreement
    Skip  msg=Feature toggle disabled for assigning fiscal exemptions scientific research
    [Documentation]    Verify that a TODO is created when there is an incorrect fiscal scientific exemption type for a structural employee agreement.
    [Tags]   C_5860   TODO   EmployerEmployeeService    StructuralEmployee  Pulsar
    [Setup]
    Pulsar cleanup
    Given I have created a company and a agreement for a structural employee
    When I set an incorrect fiscal scientific exemption type for the structural employee agreement
    Then A TODO event is created
    And The TODO event contains the correct error incorrect_fiscal_scientific_exemption_type

Verify that a TODO is created when there is an incorrect work time element for a structural employee agreement
    [Documentation]    Verify that a TODO is created when there is an incorrect work time element for a structural employee agreement.
    [Tags]  C_5861   TODO   EmployerEmployeeService    StructuralEmployee  Pulsar
    [Setup]
    Pulsar cleanup
    Given I have created a company and a agreement for a structural employee
    When I set an incorrect work time element for the structural employee agreement
    Then A TODO event is created
    And The TODO event contains the correct error incorrect_work_time_element
    And The pulsar TODO event is created for CalendarValidatedPublicEvent and ${agreement_reference} checking WORK_TIME_ELEMENT_CODE

Verify that a TODO is created when there is an invalid fictitious seniority date for a structural employee agreement
    [Documentation]    Verify that a TODO is created when there is an invalid fictitious seniority date for a structural employee agreement.
    [Tags]  C_5862   TODO   EmployerEmployeeService    StructuralEmployee  Pulsar
    [Setup]
    Pulsar cleanup
    Given I have created a company and a agreement for a structural employee
    When I set an incorrect fictitious seniority date for the structural employee agreement
    Then A TODO event is created
    And The TODO event contains the correct error incorrect_fictitious_seniority_date
    And The pulsar TODO event is created for FictitiousSeniorityDatesValidatedPublicEvent and ${agreement_reference} checking DATE

Verify that a TODO is created when there is an invalid transferred wages configuration and a invalid performance configuration for a structural employee agreement
    [Documentation]    Verify that a TODO is created when there is an invalid transferred wages configuration and a invalid performance configuration for a structural employee agreement.
    [Tags]  C_5863   TODO   EmployerEmployeeService    StructuralEmployee  Pulsar
    [Setup]
    Pulsar cleanup
    Given I have created a company and a agreement for a structural employee
    When I set an incorrect transferred wages configuration and a incorrect performance configuration for the structural employee agreement
    Then A TODO event is created
    And The TODO event contains the correct error incorrect_transferred_wages_configuration
    And The pulsar TODO event is created for TransferredWagesAndPerformancesValidatedPublicEvent and ${agreement_reference} checking CODE

*** Keywords ***
Pulsar cleanup
    Clean up  env=${ENV}

I have created a company and a agreement for a structural employee
    ${c}=  Create Basic Agreement Setup  client=${client}
    Set Suite Variable    ${setup}   ${c}[1]
    Set Suite Variable    ${factory}  ${c}[0]
    Log Dictionary   ${setup}[company]
    Log Dictionary   ${setup}[person]
    Log Dictionary   ${setup}[agreement]
    Set Suite Variable    ${agreement_reference}   ${setup}[agreement][agreement_ess_reference]

I set an invalid wage element for the structural employee agreement
    ${r}=   Set Incorrect Basic Wage For Agreement   client=${client}   setup=${setup}  basic_wage=-1
    Should Be Equal As Integers  ${r.status}   204

I set an invalid working time configuration for the structural employee agreement
    ${r}=   Set Incorrect Working Times For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set an incorrect target group deduction for the structural employee agreement
    ${r}=   Set Incorrect Target Group Deduction For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set an incorrect reimbursement amount for the structural employee agreement
    ${r}=   Set Incorrect Reimbursement Amount For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set an incorrect paid expense amount for the structural employee agreement
    ${r}=  Set Incorrect Paid Expenses Amount For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set an incorrect paymentType configuration for the structural employee agreement
    ${r}=  Set Incorrect Payment Type For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set an incorrect Bonus definition for the structural employee agreement
    ${r}=  Set Non Recurrent Definition For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set an incorrect termination reason for the structural employee agreement
    ${r}=  Set Incorrect Termination Reason For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set an incorrect joint committee for the structural employee agreement
    ${r}=  Set Incorrect Joint Committee For Agreement  client=${client}   setup=${setup}  jointCommittee=336
    Should Be Equal As Integers  ${r.status}   204

I set an incorrect gross wage element code for the structural employee agreement
    ${r}=  Set Incorrect Imposed Gross Wage For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set an incorrect wage advance amount for the structural employee agreement
    ${r}=  Set Incorrect Imposed Wage Amount For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set an incorrect stock option value for the structural employee agreement
    ${r}=  Set Incorrect Stock Value For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set an incorrect commute distance for the structural employee agreement
    ${r}=  Set Incorrect Distance Configuration For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set an incorrect bicycle allowance distance for the structural employee agreement
    ${r}=  Set Incorrect Bicycle Allowance Configuration For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set an incorrect allowance type for the structural employee agreement
    ${r}=  Set Incorrect Allowance Type For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set an incorrect fiscal scientific exemption type for the structural employee agreement
    ${r}=  Set Incorrect Fiscal Exemption Configuration For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set an incorrect work time element for the structural employee agreement
    ${r}=  Set Incorrect Work Time Element Configuration For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set an incorrect fictitious seniority date for the structural employee agreement
    ${r}=  Set Incorrect Seniority Date For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set an incorrect transferred wages configuration and a incorrect performance configuration for the structural employee agreement
    ${r}=  Set Incorrect Wage And Performance Configuration For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   201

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
    ${events}=  Pulsar Event Reader For Ess Ref  env=${ENV}  event_name=${event_type}  ess_reference=${entity_id}
    ${length}=  Get Length  ${events}
    Should Be True   ${length} > 0  msg=f"No todo item found for ${event_type} and key: ${entity_id}"
    ${result}=  Find In Todo Event  todo_events=${events}  ess_ref=${entity_id}  validation_err=${key_to_check}
    Log Dictionary  ${result}
    ${length}=  Get Length  ${result}
    Should Be True   ${length} > 0  msg="No validation error found for: ${key_to_check}"