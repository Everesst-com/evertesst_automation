*** Settings ***
Documentation     Test for the error functionality regarding managing director agreements.
Resource   tests/resources/pulsar.resource

Test Setup  Pulsar cleanup
Test Teardown  Close Pulsar Client  ${pulsar_client}

Library    resources/test_helpers_todos.py
Library    utils/json_helpers.py
Library    ExceptionTracebackListener.py   ${report_created}   ERROR

*** Variables ***
${client}
${report_created}
${ENV}
${pulsar_client}
${factory}
${setup}
${agreement_reference}
${events} 

*** test cases ***
Verify that there will be an error event when there is an invalid paid expense definition
    [Documentation]    Verify that an error event is created when there is an invalid paid expense definition.
    [Tags]  C_5803  TODO  ManagingDirector  Pulsar
    Given I have created a company and an agreement for a managing director
    When I set an invalid paid expense definition for the company car
    Then an error event is created internally
    And The pulsar event PaidExpensesValidatedPublicEvent is created for ${agreement_reference} checking on error DEFINITION

Verify that there will be an error event when there is an invalid imposed wage element base amount
    [Documentation]    Verify that an error event is created when there is an invalid imposed wage element.
    [Tags]    C_5804  TODO   ManagingDirector  Regression  Pulsar
    Given I have created a company and an agreement for a managing director
    When I set an invalid imposed wage element for the managing director
    Then an error event is created internally
    And The pulsar event ImposedGrossWageElementsValidatedPublicEvent is created for ${agreement_reference} checking on error BASE_AMOUNT

Verify that there will be an error event when there is an invalid stock option definition
    [Documentation]    Verify that an error event is created when there is an invalid stock option definition.
    [Tags]  C_5805   TODO   ManagingDirector  Pulsar
    Given I have created a company and an agreement for a managing director
    When I set an invalid stock option definition for the managing director
    Then an error event is created internally
    And The pulsar event FinancialProductsValidatedPublicEvent is created for ${agreement_reference} checking on error STOCK_OPTION_VALUATED_PERCENTAGE

Verify that there will be an error event when there is an invalid wage advances amount
    [Documentation]    Verify that an error event is created when there is an invalid stock option definition.
    [Tags]  C_5806   TODO   ManagingDirector  Pulsar
    Given I have created a company and an agreement for a managing director
    When I set an invalid wage advances amount for the managing director
    Then an error event is created internally
    And The pulsar event ImposedWageAdvancesValidatedPublicEvent is created for ${agreement_reference} checking on error AMOUNT

Verify that there will be an error event when there is an invalid reimbursement definition
    [Documentation]    Verify that an error event is created when there is an invalid reimbursement definition.
    [Tags]  C_5807   TODO   ManagingDirector  Pulsar
    Given I have created a company and an agreement for a managing director
    When I set an invalid reimbursement definition for the managing director
    Then an error event is created internally
    And The pulsar event ReimbursementsValidatedPublicEvent is created for ${agreement_reference} checking on error DEFINITION

Verify that there will be an error event when there is an invalid payment information
    [Documentation]    Verify that an error event is created when there is an invalid payment information.
    [Tags]  C_5808  TODO   ManagingDirector  Pulsar
    Given I have created a company and an agreement for a managing director
    When I set an invalid payment method for the managing director
    Then an error event is created internally
    And The pulsar event ManagingDirectorAgreementValidatedPublicEvent is created for ${agreement_reference} checking on error PERSON_BANK_ACCOUNT_BIC

Verify that there will be an error event when there is an invalid imposed net amount
    [Documentation]    Verify that an error event is created when there is an invalid imposed net amount.
    [Tags]  C_5809   TODO    ManagingDirector  Pulsar
    Given I have created a company and an agreement for a managing director
    When I set an invalid imposed net amount for the managing director
    Then an error event is created internally
    And The pulsar event ImposedNetAmountsValidatedPublicEvent is created for ${agreement_reference} checking on error AMOUNT

Verify that there will be an error event when there is an invalid imposed tax withholdings amount
    [Documentation]    Verify that an error event is created when there is an invalid imposed tax withholdings amount.
    [Tags]   C_5810   TODO    ManagingDirector  Pulsar
    Given I have created a company and an agreement for a managing director
    When I set an invalid imposed tax withholdings amount for the managing director
    Then an error event is created internally
    And The pulsar event ImposedTaxWithholdingsValidatedPublicEvent is created for ${agreement_reference} checking on error AMOUNT

Verify that there will be an error event when there is an invalid extended wage calculation end date
    [Documentation]    Verify that an error event is created when there is an invalid extended wage calculation end date.
    [Tags]  C_5811   TODO    ManagingDirector  Pulsar
    Given I have created a company and an agreement for a managing director
    When I set an invalid extended wage calculation end date for the managing director
    Then an error event is created internally
    And The pulsar event ExtendedWageCalculationEndDateValidatedPublicEvent is created for ${agreement_reference} checking on error EXTENDED_WAGE_CALCULATION_END_DATE

*** Keywords ***
I have created a company and an agreement for a managing director
    ${c}=  Create Basic Agreement Setup  client=${client}   agreement_type=MANAGING_DIRECTOR
    Set Suite Variable    ${setup}   ${c}[1]
    Set Suite Variable    ${factory}  ${c}[0]
    Log Dictionary   ${setup}[company]
    Log Dictionary   ${setup}[person]
    Log Dictionary   ${setup}[agreement]
    Capture Created Data    company   ${setup}[company]
    Capture Created Data    person   ${setup}[person]
    Capture Created Data    agreement   ${setup}[agreement]
    Set Suite Variable    ${agreement_reference}   ${setup}[agreement][agreement_ess_reference]

I set an invalid paid expense definition for the company car
    ${r}=  Set Incorrect Paid Expenses For Agreement   client=${client}   setup=${setup}
    Should Be Equal As Integers   ${r}[status]   204

I set an invalid imposed wage element for the managing director
    ${r}=  Set Incorrect Imposed Wage Element For Agreement   client=${client}   setup=${setup}
    Should Be Equal As Integers   ${r}[status]   204

I set an invalid stock option definition for the managing director
    ${r}=  Set Incorrect Stock Options For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers   ${r}[status]   204

I set an invalid wage advances amount for the managing director
    ${r}=  Set Incorrect Imposed Wage Amount For Agreement   client=${client}   setup=${setup}
    Should Be Equal As Integers   ${r}[status]   204

I set an invalid reimbursement definition for the managing director
    ${r}=  Set Incorrect Reimbursement Definition For Agreement   client=${client}   setup=${setup}
    Should Be Equal As Integers   ${r}[status]   204

I set an invalid payment method for the managing director
    ${r}=  Set Incorrect Payment Information For Agreement   client=${client}   setup=${setup}
    Should Be Equal As Integers   ${r}[status]   204

I set an invalid imposed net amount for the managing director
    ${r}=  Set Incorrect Imposed Net Amount For Agreement   client=${client}   setup=${setup}
    Should Be Equal As Integers   ${r}[status]   204

I set an invalid imposed tax withholdings amount for the managing director
    ${r}=  Set Incorrect Tax Withholding For Agreement   client=${client}   setup=${setup}
    Should Be Equal As Integers   ${r}[status]   204

I set an invalid extended wage calculation end date for the managing director
    ${r}=  Set Incorrect Extended Wage Calculation End For Agreement   client=${client}   setup=${setup}
    Should Be Equal As Integers   ${r}[status]   204

an error event is created internally
    ${event}=   Get Todo event For Company   client=${client}   company_id=${setup}[company][company_id]
    Log List   ${event}
    Should not be empty   ${event}  msg=TODO event not found for the company
    Set Suite Variable   ${events}   ${event}