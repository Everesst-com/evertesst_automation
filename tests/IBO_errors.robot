*** Settings ***
Documentation     Test for the error functionality regarding IBO agreements.
Resource   tests/resources/pulsar.resource

Test Setup  Pulsar cleanup
Test Teardown  Close Pulsar Client  ${pulsar_client}

Library    resources/test_helpers_todos.py
Library    utils/json_helpers.py
Library    ExceptionTracebackListener.py   ${report_created}   ERROR

*** Variables ***
${report_created}
${factory}
${setup}
${agreement_reference}
${events}

*** Test Cases ***
Verify that there will be an error when there is an invalid payment type for the agreement
    Skip  msg="IBO is not enabled yet"
    [Documentation]  This test check if an valiation error is created when there is an invalid payment type set
    [Tags]  C_12868  TODO  Pulsar  IBO
    Given I have created a company and an IBO agreement
    When I set the incorrect payment type for the agreement
    Then an error event is created internally
    And The pulsar event IndividualVocationalTrainingAgreementValidatedPublicEvent is created for ${agreement_reference} checking on error PAYMENT_TYPE

Verify that there will be an error when there is an invalid payment information for the agreement
    Skip  msg="IBO is not enabled yet"
    [Tags]  C_12869  TODO  Pulsar  IBO
    Given I have created a company and an IBO agreement
    When I set the incorrect payment information for the agreement
    Then an error event is created internally
    And The pulsar event IndividualVocationalTrainingAgreementValidatedPublicEvent is created for ${agreement_reference} checking on error PAYMENT_INFORMATION

Verify that an error event is created when there is an invalid working time configuration in a IBO agreement
    Skip  msg="IBO is not enabled yet"
    [Tags]  C_12870  TODO  Pulsar  IBO
    Given I have created a company and an IBO agreement
    When I set an invalid working time configuration for the agreement
    Then an error event is created internally
    And The pulsar event IndividualVocationalTrainingAgreementValidatedPublicEvent is created for ${agreement_reference} checking on error WORK_TIME_ELEMENT_CODE

Verify that an error event is created when there is an invalid reimbursement amount set in a IBO agreement
    Skip  msg="IBO is not enabled yet"
    [Tags]  C_12871  TODO  Pulsar  IBO
    Given I have created a company and an IBO agreement
    When I set an incorrect reimbursement amount for the agreement
    Then an error event is created internally
    And The pulsar event ReimbursementsValidatedPublicEvent is created for ${agreement_reference} checking on error AMOUNT

Verify that an error event is generated when there is an invalid termination reason set for the agremeent
    Skip  msg="IBO is not enabled yet"
    [Tags]  C_12872  TODO  Pulsar  IBO
    Given I have created a company and an IBO agreement
    When I set an incorrect Termination reason for the IBO agreement
    Then an error event is created internally
    And The pulsar event IndividualVocationalTrainingAgreementValidatedPublicEvent is created for ${agreement_reference} checking on error TERMINATION_REASON

Verify than an error event is generated when there is an incorrect Joint Committee set for the agreement
    Skip  msg="IBO is not enabled yet"
    [Tags]  C_12873  TODO  Pulsar  IBO
    Given I have created a company and an IBO agreement
    When I set an incorrect joint committee for the agreement
    Then an error event is created internally
    And The pulsar event IndividualVocationalTrainingAgreementValidatedPublicEvent is created for ${agreement_reference} checking on error JOINT_COMMITEE

Verify than an error event is generated when there is an incorrect wage adances amount set for the agreement
    Skip  msg="IBO is not enabled yet"
    [Tags]  C_12874  TODO  Pulsar  IBO
    Given I have created a company and an IBO agreement
    When I set an incorrect wage advance amount for the agreement
    Then an error event is created internally
    And The pulsar event ImposedWageAdvancesValidatedPublicEvent is created for ${agreement_reference} checking on error AMOUNT

Verify than an error event is generated when there is an incorrect impossed gross wage element set for the agreement
    Skip  msg="IBO is not enabled yet"
    [Tags]  C_12875  TODO  Pulsar  IBO
    Given I have created a company and an IBO agreement
    When I set an incorrect gross wage element code for the agreement
    Then an error event is created internally
    And The pulsar event ImposedGrossWageElementsValidatedPublicEvent is created for ${agreement_reference} checking on error CODE

Verify than an error event is generated when there is an incorrect commute distance set for the agreement
    Skip  msg="IBO is not enabled yet"
    [Tags]  C_12876  TODO  Pulsar  IBO
    Given I have created a company and an IBO agreement
    When I set an incorrect commute distance for the agreement
    Then an error event is created internally
    And The pulsar event CommutesValidatedPublicEvent is created for ${agreement_reference} checking on error DISTANCE

Verify than an error event is generated when there is an incorrect bicycle allowance distance set for the agreement
    Skip  msg="IBO is not enabled yet"
    [Tags]  C_12877  TODO  Pulsar  IBO
    Given I have created a company and an IBO agreement
    When I set an incorrect bicycle allowance distance for the agreement
    Then an error event is created internally
    And The pulsar event BicycleAllowancesValidatedPublicEvent is created for ${agreement_reference} checking on error DISTANCE

Verify than an error event is generated when there is an incorrect work time set for the agreement
    Skip  msg="IBO is not enabled yet"
    [Tags]  C_12878  TODO  Pulsar  IBO
    Given I have created a company and an IBO agreement
    When I set an incorrect work time element for the agreement
    Then an error event is created internally
    And The pulsar event CalendarValidatedPublicEvent is created for ${agreement_reference} checking on error WORK_TIME_ELEMENT_CODE


*** Keywords ***
I have created a company and an IBO agreement
    ${c}=  Create Basic Agreement Setup  client=${client}   agreement_type=IBO
    Set Test Variable    ${setup}   ${c}[1]
    Set Test Variable    ${factory}  ${c}[0]
    Log Dictionary   ${setup}[company]
    Log Dictionary   ${setup}[person]
    Log Dictionary   ${setup}[agreement]
    Capture Created Data    company   ${setup}[company]
    Capture Created Data    person   ${setup}[person]
    Capture Created Data    agreement   ${setup}[agreement]
    Set Test Variable    ${agreement_reference}   ${setup}[agreement][agreement_ess_reference]

I set the incorrect payment type for the agreement
    ${r}=  Set Incorrect Payment Type For Agreement  client=${client}  setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set the incorrect payment information for the agreement
    ${r}=  Set Incorrect Payment Information For Agreement  client=${client}  setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set an invalid working time configuration for the agreement
    ${r}=   Set Incorrect Working Times For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set an incorrect reimbursement amount for the agreement
    ${r}=   Set Incorrect Reimbursement Amount For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set an incorrect joint committee for the agreement
    ${r}=  Set Incorrect Joint Committee For IBO Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set an incorrect Termination reason for the IBO agreement
    ${r}=  Set Incorrect Termination Reason For Ibo  client=${client}  setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set an incorrect wage advance amount for the agreement
    ${r}=  Set Incorrect Imposed Wage Amount For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set an incorrect commute distance for the agreement
    ${r}=  Set Incorrect Distance Configuration For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set an incorrect gross wage element code for the agreement
    ${r}=  Set Incorrect Imposed Gross Wage For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set an incorrect bicycle allowance distance for the agreement
    ${r}=  Set Incorrect Bicycle Allowance Configuration For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

I set an incorrect work time element for the agreement
    ${r}=  Set Incorrect Work Time Element Configuration For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204

an error event is created internally
    ${event}=   Get Todo event For Company   client=${client}   company_id=${setup}[company][company_id]
    Log List   ${event}
    Should not be empty   ${event}  msg=TODO event not found for the company
    Set Test Variable   ${events}   ${event}