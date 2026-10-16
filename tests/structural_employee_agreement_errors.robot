*** Settings ***
Documentation     Test suite for verifying TODO events are created for structural employee agreement configurations.
Resource   tests/resources/pulsar.resource

Test Setup  Pulsar cleanup
Test Teardown  Close Pulsar Client  ${pulsar_client}

Library    resources/test_helpers_todos.py
Library    utils/json_helpers.py
Library    ExceptionTracebackListener.py   ${report_created}   ERROR

*** Variables ***
${client}
${report_created}
${pulsar_client}
${ENV}
${factory}
${setup}
${agreement_reference}
${events}

*** Test Cases ***
Verify that an error event is created when there is an invalid wage element in a structural employee agreement
    [Documentation]    Verify that an error event is created when there is an invalid wage element in a structural employee agreement.
    [Tags]  C_5845   TODO   BasicWagesValidatedPublicEvent    StructuralAgreement  Pulsar
    Given I have created a company and an agreement for a structural employee
    When I set an invalid wage element for the structural employee agreement
    Then an error event is created internally
    And The pulsar event BasicWagesValidatedPublicEvent is created for ${agreement_reference} checking on error FULL_TIME_BASIC_WAGE

Verify that an error event is created when there is an invalid working time configuration in a structural employee agreement
    [Documentation]    Verify that an error event is created when there is an invalid working time configuration in a structural employee agreement.
    [Tags]  C_5846   TODO   StructuralEmployeeAgreementValidatedPublicEvent    StructuralAgreement  Pulsar
    Given I have created a company and an agreement for a structural employee
    When I set an invalid working time configuration for the structural employee agreement
    Then an error event is created internally
    And The pulsar event StructuralEmployeeAgreementValidatedPublicEvent is created for ${agreement_reference} checking on error WORKING_TIME_DAYS

Verify that an error event is created when there is an invalid target group deduction configuration in a structural employee agreement
    [Documentation]    Verify that an error event is created when there is an invalid target group deduction configuration in a structural employee agreement.
    [Tags]  C_5847   TODO   EmploymentTargetGroupDeductionsValidatedPublicEvent    StructuralAgreement  Pulsar
    Given I have created a company and an agreement for a structural employee
    When I set an incorrect target group deduction for the structural employee agreement
    Then an error event is created internally
    And The pulsar event EmploymentTargetGroupDeductionsValidatedPublicEvent is created for ${agreement_reference} checking on error NO_RECENT_SUSTAINABLE_WORK_EXPERIENCE_FLANDERS_START_DATE

Verify that an error event is created when there is an invalid reimbursement amount in a structural employee agreement
    [Documentation]    Verify that an error event is created when there is an invalid reimbursement amount in a structural employee agreement.
    [Tags]  C_5848   TODO   ReimbursementsValidatedPublicEvent    StructuralAgreement  Pulsar
    Given I have created a company and an agreement for a structural employee
    When I set an incorrect reimbursement amount for the structural employee agreement
    Then an error event is created internally
    And The pulsar event ReimbursementsValidatedPublicEvent is created for ${agreement_reference} checking on error AMOUNT

Verify that an error event is created when there is an invalid paid expense amount in a structural employee agreement
    [Documentation]    Verify that an error event is created when there is an invalid paid expense amount in a structural employee agreement.
    [Tags]  C_5849   TODO   PaidExpensesValidatedPublicEvent    StructuralAgreement  Pulsar
    Given I have created a company and an agreement for a structural employee
    When I set an incorrect paid expense amount for the structural employee agreement
    Then an error event is created internally
    And The pulsar event PaidExpensesValidatedPublicEvent is created for ${agreement_reference} checking on error AMOUNT

Verify that an error event is created when there is an invalid payment configuration in a structural employee agreement
    [Documentation]    Verify that an error event is created when there is an invalid payment configuration in a structural employee agreement.
    [Tags]  C_5850   TODO   StructuralEmployeeAgreementValidatedPublicEvent    StructuralAgreement  Pulsar
    Given I have created a company and an agreement for a structural employee
    When I set an incorrect paymentType configuration for the structural employee agreement
    Then an error event is created internally
    And The pulsar event StructuralEmployeeAgreementValidatedPublicEvent is created for ${agreement_reference} checking on error PAYMENT_TYPE

Verify that an error event is created when there is an invalid Bonus definition in a structural employee agreement
    [Documentation]    Verify that an error event is created when there is an invalid Bonus definition in a structural employee agreement.
    [Tags]  C_5851   TODO   NonRecurrentResultRelatedBonusesValidatedPublicEvent    StructuralAgreement  Pulsar
    Given I have created a company and an agreement for a structural employee
    When I set an incorrect Bonus definition for the structural employee agreement
    Then an error event is created internally
    And The pulsar event NonRecurrentResultRelatedBonusesValidatedPublicEvent is created for ${agreement_reference} checking on error DEFINITION

Verify that an error event is created when there is an invalid termination reason
    [Documentation]    Verify that an error event is created when there is an invalid termination reason in a structural employee agreement.
    [Tags]  C_5852   TODO   StructuralEmployeeAgreementValidatedPublicEvent    StructuralAgreement  Pulsar
    Given I have created a company and an agreement for a structural employee
    When I set an incorrect termination reason for the structural employee agreement
    Then an error event is created internally
    And The pulsar event StructuralEmployeeAgreementValidatedPublicEvent is created for ${agreement_reference} checking on error TERMINATION_REASON

Verify that an error event is created when there is an invalid joint committee
    Skip  msg=Changed to hard validation error so no TODO is generated anymore
    [Documentation]    Verify that an error event is created when there is an invalid joint committee in a structural employee agreement.
    [Tags]  C_5853   TODO  StructuralAgreement
    Given I have created a company and an agreement for a structural employee
    When I set an incorrect joint committee for the structural employee agreement
    Then an error event is created internally
    And The pulsar event StructuralEmployeeAgreementValidatedPublicEvent is created for ${agreement_reference} checking on error JOINT_COMMITTEE

Verify that an error event is created when there is an invalid gross wage element code in a structural employee agreement
    [Documentation]    Verify that an error event is created when there is an invalid gross wage element code in a structural employee agreement.
    [Tags]  C_5854   TODO   ImposedGrossWageElementsValidatedPublicEvent    StructuralAgreement  Regression  Pulsar
    Given I have created a company and an agreement for a structural employee
    When I set an incorrect gross wage element code for the structural employee agreement
    Then an error event is created internally
    And The pulsar event ImposedGrossWageElementsValidatedPublicEvent is created for ${agreement_reference} checking on error CODE

Verify that an error event is created when there is an incorrect wage advance amount in a structural employee agreement
    [Documentation]    Verify that an error event is created when there is an incorrect wage advance amount in a structural employee agreement.
    [Tags]  C_5855   TODO   ImposedWageAdvancesValidatedPublicEvent    StructuralAgreement  Pulsar
    Given I have created a company and an agreement for a structural employee
    When I set an incorrect wage advance amount for the structural employee agreement
    Then an error event is created internally
    And The pulsar event ImposedWageAdvancesValidatedPublicEvent is created for ${agreement_reference} checking on error AMOUNT

Verify that an error event is created when there is an incorrect stock option value in a structural employee agreement
    Skip  msg="See ESD-2491"
    [Documentation]    Verify that an error event is created when there is an incorrect stock option value in a structural employee agreement.
    [Tags]   C_5856   TODO   FinancialProductsValidatedPublicEvent    StructuralAgreement  Regression  Pulsar
    Given I have created a company and an agreement for a structural employee
    When I set an incorrect stock option value for the structural employee agreement
    Then an error event is created internally
    And The pulsar event FinancialProductsValidatedPublicEvent is created for ${agreement_reference} checking on error STOCK_OPTION_VALUE

Verify that an error event is created when there is an incorrect commute distance for a structural employee agreement
    [Documentation]    Verify that an error event is created when there is an incorrect commute distance for a structural employee agreement.
    [Tags]  C_5857   TODO   CommutesValidatedPublicEvent    StructuralAgreement  Regression  Pulsar
    Given I have created a company and an agreement for a structural employee
    When I set an incorrect commute distance for the structural employee agreement
    Then an error event is created internally
    And The pulsar event CommutesValidatedPublicEvent is created for ${agreement_reference} checking on error DISTANCE

Verify that an error event is created when there is an incorrect bicycle allowance distance for a structural employee agreement
    [Documentation]    Verify that an error event is created when there is an incorrect bicycle allowance distance for a structural employee agreement.
    [Tags]  C_5858   TODO   BicycleAllowancesValidatedPublicEvent    StructuralAgreement  Regression  Pulsar
    Given I have created a company and an agreement for a structural employee
    When I set an incorrect bicycle allowance distance for the structural employee agreement
    Then an error event is created internally
    And The pulsar event BicycleAllowancesValidatedPublicEvent is created for ${agreement_reference} checking on error DISTANCE

Verify that an error event is created when there is an incorrect allowance type for a structural employee agreement
    [Documentation]    Verify that an error event is created when there is an incorrect allowance type for a structural employee agreement.
    [Tags]  C_5859   TODO   ActivationAllowanceValidatedPublicEvent    StructuralAgreement  Pulsar
    Given I have created a company and an agreement for a structural employee
    When I set an incorrect allowance type for the structural employee agreement
    Then an error event is created internally
    And The pulsar event ActivationAllowanceValidatedPublicEvent is created for ${agreement_reference} checking on error TYPE

Verify that an error event is created when there is an incorrect fiscal scientific exemption type for a structural employee agreement
    Skip  msg=Feature toggle disabled for assigning fiscal exemptions scientific research
    [Documentation]    Verify that an error event is created when there is an incorrect fiscal scientific exemption type for a structural employee agreement.
    [Tags]   C_5860   TODO   StructuralAgreement
    Given I have created a company and an agreement for a structural employee
    When I set an incorrect fiscal scientific exemption type for the structural employee agreement
    Then an error event is created internally
    And The pulsar event FiscalExemptionsScientificResearchValidatedPublicEvent is created for ${agreement_reference} checking on error FISCAL_EXEMPTION_SCIENTIFIC_RESEARCH_TYPE

Verify that an error event is created when there is an incorrect work time element for a structural employee agreement
    [Documentation]    Verify that an error event is created when there is an incorrect work time element for a structural employee agreement.
    [Tags]  C_5861   TODO   CalendarValidatedPublicEvent    StructuralAgreement  Pulsar
    Given I have created a company and an agreement for a structural employee
    When I set an incorrect work time element for the structural employee agreement
    Then an error event is created internally
    And The pulsar event CalendarValidatedPublicEvent is created for ${agreement_reference} checking on error WORK_TIME_ELEMENT_CODE

Verify that an error event is created when there is an invalid fictitious seniority date for a structural employee agreement
    [Documentation]    Verify that an error event is created when there is an invalid fictitious seniority date for a structural employee agreement.
    [Tags]  C_5862   TODO   FictitiousSeniorityDatesValidatedPublicEvent    StructuralAgreement  Pulsar
    Given I have created a company and an agreement for a structural employee
    When I set an incorrect fictitious seniority date for the structural employee agreement
    Then an error event is created internally
    And The pulsar event FictitiousSeniorityDatesValidatedPublicEvent is created for ${agreement_reference} checking on error DATE

Verify that an error event is created when there is an invalid transferred wages configuration and a invalid performance configuration for a structural employee agreement
    [Documentation]    Verify that an error event is created when there is an invalid transferred wages configuration and a invalid performance configuration for a structural employee agreement.
    [Tags]  C_5863   TODO   TransferredWagesAndPerformancesValidatedPublicEvent    StructuralAgreement  Pulsar
    Given I have created a company and an agreement for a structural employee
    When I set an incorrect transferred wages configuration and an incorrect performance configuration for the structural employee agreement
    Then an error event is created internally
    And The pulsar event TransferredWagesAndPerformancesValidatedPublicEvent is created for ${agreement_reference} checking on error CODE

*** Keywords ***
I have created a company and an agreement for a structural employee
    ${c}=  Create Basic Agreement Setup  client=${client}
    Set Test Variable    ${setup}   ${c}[1]
    Set Test Variable    ${factory}  ${c}[0]
    Log Dictionary   ${setup}[company]
    Log Dictionary   ${setup}[person]
    Log Dictionary   ${setup}[agreement]
    Capture Created Data    company   ${setup}[company]
    Capture Created Data    person   ${setup}[person]
    Capture Created Data    agreement   ${setup}[agreement]
    Set Test Variable    ${agreement_reference}   ${setup}[agreement][agreement_ess_reference]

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
    ${r}=  Set Incorrect Joint Committee For Structural Agreement  client=${client}   setup=${setup}   jointCommittee=999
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

I set an incorrect transferred wages configuration and an incorrect performance configuration for the structural employee agreement
    ${r}=  Set Incorrect Wage And Performance Configuration For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   201

an error event is created internally
    ${event}=   Get Todo event For Company   client=${client}   company_id=${setup}[company][company_id]
    Log List   ${event}
    Should not be empty   ${event}  msg=TODO event not found for the company
    Set Test Variable   ${events}   ${event}

The TODO event contains the correct error ${error_to_check}
    ${event}=  Find Todo Event For Company  todo_events=${events}   company_ess_reference=${setup}[company][company_ess_reference]
    Should Not Be Empty   ${event}  msg=TODO event with the expected error ${error_to_check} not found
    Log Dictionary   ${event}