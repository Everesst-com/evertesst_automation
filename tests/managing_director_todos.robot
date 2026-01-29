*** Settings ***
Documentation     Test for the todos functionality regarding managing director agreements.
Library    Collections
Library    resources/test_helpers_todos.py

*** Variables ***
${client}
${factory}
${setup}
${agreement_reference}

*** test cases ***
Verify that there will be a TODO when there is an invalid paid expense definition
    [Documentation]    Verify that a TODO is created when there is an invalid paid expense definition.
    [Tags]    TODO   EmployerEmployeeService    ManagingDirector
    Given I have created a company and a agreement for a managing director
    When I set an invalid paid expense definition for the company car
    Then A TODO event is created  event_type=PaidExpensesValidatedPublicEvent   entity_id=${agreement_reference}  key_to_check=DEFINITION  id_field=agreementEssReference

Verify that there will be a TODO when there is an invalid imposed wage element base amount
    [Documentation]    Verify that a TODO is created when there is an invalid imposed wage element.
    [Tags]    TODO   EmployerEmployeeService    ManagingDirector
    Given I have created a company and a agreement for a managing director
    When I set an invalid imposed wage element for the managing director
    Then A TODO event is created  event_type=ImposedGrossWageElementsValidatedPublicEvent   entity_id=${agreement_reference}  key_to_check=BASE_AMOUNT  id_field=agreementEssReference

Verify that there will be a TODO when there is an invalid stock option definition
    [Documentation]    Verify that a TODO is created when there is an invalid stock option definition.
    [Tags]    TODO   EmployerEmployeeService    ManagingDirector
    Given I have created a company and a agreement for a managing director
    When I set an invalid stock option definition for the managing director
    Then A TODO event is created  event_type=FinancialProductsValidatedPublicEvent   entity_id=${agreement_reference}  key_to_check=STOCK_OPTION_VALUATED_PERCENTAGE  id_field=agreementEssReference

Verify that there will be a TODO when there is an invalid wage advances amount
    [Documentation]    Verify that a TODO is created when there is an invalid stock option definition.
    [Tags]    TODO   EmployerEmployeeService    ManagingDirector
    Given I have created a company and a agreement for a managing director
    When I set an invalid wage advances amount for the managing director
    Then A TODO event is created  event_type=ImposedWageAdvancesValidatedPublicEvent   entity_id=${agreement_reference}  key_to_check=AMOUNT  id_field=agreementEssReference

Verify that there will be a TODO when there is an invalid reimbursement definition
    [Documentation]    Verify that a TODO is created when there is an invalid reimbursement definition.
    [Tags]    TODO   EmployerEmployeeService    ManagingDirector
    Given I have created a company and a agreement for a managing director
    When I set an invalid reimbursement definition for the managing director
    Then A TODO event is created  event_type=ReimbursementsValidatedPublicEvent   entity_id=${agreement_reference}  key_to_check=DEFINITION  id_field=agreementEssReference

Verify that there will be a TODO when there is an invalid payment information
    [Documentation]    Verify that a TODO is created when there is an invalid payment information.
    [Tags]    TODO   EmployerEmployeeService    ManagingDirector
    Given I have created a company and a agreement for a managing director
    When I set an invalid payment method for the managing director
    Then A TODO event is created  event_type=ManagingDirectorAgreementValidatedPublicEvent   entity_id=${agreement_reference}  key_to_check=PERSON_BANK_ACCOUNT_BIC  id_field=agreementEssReference

Verify that there will be a TODO when there is an invalid imposed net amount
    [Documentation]    Verify that a TODO is created when there is an invalid imposed net amount.
    [Tags]    TODO   EmployerEmployeeService    ManagingDirector
    Given I have created a company and a agreement for a managing director
    When I set an invalid imposed net amount for the managing director
    Then A TODO event is created  event_type=ImposedNetAmountsValidatedPublicEvent   entity_id=${agreement_reference}  key_to_check=AMOUNT  id_field=agreementEssReference

Verify that there will be a TODO when there is an invalid imposed tax withholdings amount
    [Documentation]    Verify that a TODO is created when there is an invalid imposed tax withholdings amount.
    [Tags]    TODO   EmployerEmployeeService    ManagingDirector
    Given I have created a company and a agreement for a managing director
    When I set an invalid imposed tax withholdings amount for the managing director
    Then A TODO event is created  event_type=ImposedTaxWithholdingsValidatedPublicEvent   entity_id=${agreement_reference}  key_to_check=AMOUNT  id_field=agreementEssReference

Verify that there will be a TODO when there is an invalid extended wage calculation end date
    [Documentation]    Verify that a TODO is created when there is an invalid extended wage calculation end date.
    [Tags]    TODO   EmployerEmployeeService    ManagingDirector
    Given I have created a company and a agreement for a managing director
    When I set an invalid extended wage calculation end date for the managing director
    Then A TODO event is created  event_type=ExtendedWageCalculationEndDateValidatedPublicEvent   entity_id=${agreement_reference}  key_to_check=EXTENDED_WAGE_CALCULATION_END_DATE  id_field=agreementEssReference

*** Keywords ***
I have created a company and a agreement for a managing director
    ${c}=  Create Basic Agreement Setup  client=${client}   agreement_type=MANAGING_DIRECTOR
    Set Suite Variable    ${setup}   ${c}[1]
    Set Suite Variable    ${factory}  ${c}[0]
    Log Dictionary   ${setup}[company]
    Log Dictionary   ${setup}[person]
    Log Dictionary   ${setup}[agreement]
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

A TODO event is created
    [Arguments]   ${event_type}   ${key_to_check}   ${entity_id}    ${id_field}
    ${event}=  Get Todo Event   factory=${factory}   event_type=${event_type}   entity_id=${entity_id}   id_field=${id_field}
    Should Not Be Empty   ${event}
    Log Dictionary   ${event}
    Should Contain   ${event}[validationErrors][0][valueByKey]   ${key_to_check}