*** Settings ***
Documentation     Test for the todos functionality regarding managing director agreements.
Library    Collections
Library    resources/test_helpers_todos.py
Library    resources/test_helpers_events.py

*** Variables ***
${client}
${factory}
${setup}
${agreement_reference}

*** test cases ***
Verify that there will be a TODO when there is an invalid paid expense definition
    [Documentation]    Verify that a TODO is created when there is an invalid paid expense definition.
    [Tags]  C_5803  TODO   EmployerEmployeeService    ManagingDirector
    Given I have created a company and a agreement for a managing director
    When I set an invalid paid expense definition for the company car
    Then A TODO event is created for PaidExpensesValidatedPublicEvent and ${agreement_reference} and id field agreementEssReference checking DEFINITION

Verify that there will be a TODO when there is an invalid imposed wage element base amount
    [Documentation]    Verify that a TODO is created when there is an invalid imposed wage element.
    [Tags]    C_5804  TODO   EmployerEmployeeService    ManagingDirector  Regression
    Given I have created a company and a agreement for a managing director
    When I set an invalid imposed wage element for the managing director
    Then A TODO event is created for ImposedGrossWageElementsValidatedPublicEvent and ${agreement_reference} and id field agreementEssReference checking BASE_AMOUNT

Verify that there will be a TODO when there is an invalid stock option definition
    [Documentation]    Verify that a TODO is created when there is an invalid stock option definition.
    [Tags]  C_5805   TODO   EmployerEmployeeService    ManagingDirector
    Given I have created a company and a agreement for a managing director
    When I set an invalid stock option definition for the managing director
    Then A TODO event is created for FinancialProductsValidatedPublicEvent and ${agreement_reference} and id field agreementEssReference checking STOCK_OPTION_VALUATED_PERCENTAGE

Verify that there will be a TODO when there is an invalid wage advances amount
    [Documentation]    Verify that a TODO is created when there is an invalid stock option definition.
    [Tags]  C_5806   TODO   EmployerEmployeeService    ManagingDirector
    Given I have created a company and a agreement for a managing director
    When I set an invalid wage advances amount for the managing director
    Then A TODO event is created for ImposedWageAdvancesValidatedPublicEvent and ${agreement_reference} and id field agreementEssReference checking AMOUNT

Verify that there will be a TODO when there is an invalid reimbursement definition
    [Documentation]    Verify that a TODO is created when there is an invalid reimbursement definition.
    [Tags]  C_5807   TODO   EmployerEmployeeService    ManagingDirector
    Given I have created a company and a agreement for a managing director
    When I set an invalid reimbursement definition for the managing director
    Then A TODO event is created for ReimbursementsValidatedPublicEvent and ${agreement_reference} and id field agreementEssReference checking DEFINITION

Verify that there will be a TODO when there is an invalid payment information
    [Documentation]    Verify that a TODO is created when there is an invalid payment information.
    [Tags]  C_5808  TODO   EmployerEmployeeService    ManagingDirector
    Given I have created a company and a agreement for a managing director
    When I set an invalid payment method for the managing director
    Then A TODO event is created for ManagingDirectorAgreementValidatedPublicEvent and ${agreement_reference} and id field agreementEssReference checking PERSON_BANK_ACCOUNT_BIC

Verify that there will be a TODO when there is an invalid imposed net amount
    [Documentation]    Verify that a TODO is created when there is an invalid imposed net amount.
    [Tags]  C_5809   TODO   EmployerEmployeeService    ManagingDirector
    Given I have created a company and a agreement for a managing director
    When I set an invalid imposed net amount for the managing director
    Then A TODO event is created for ImposedNetAmountsValidatedPublicEvent and ${agreement_reference} and id field agreementEssReference checking AMOUNT

Verify that there will be a TODO when there is an invalid imposed tax withholdings amount
    [Documentation]    Verify that a TODO is created when there is an invalid imposed tax withholdings amount.
    [Tags]   C_5810   TODO   EmployerEmployeeService    ManagingDirector
    Given I have created a company and a agreement for a managing director
    When I set an invalid imposed tax withholdings amount for the managing director
    Then A TODO event is created for ImposedTaxWithholdingsValidatedPublicEvent and ${agreement_reference} and id field agreementEssReference checking AMOUNT

Verify that there will be a TODO when there is an invalid extended wage calculation end date
    [Documentation]    Verify that a TODO is created when there is an invalid extended wage calculation end date.
    [Tags]  C_5811   TODO   EmployerEmployeeService    ManagingDirector
    Given I have created a company and a agreement for a managing director
    When I set an invalid extended wage calculation end date for the managing director
    Then A TODO event is created for ExtendedWageCalculationEndDateValidatedPublicEvent and ${agreement_reference} and id field agreementEssReference checking EXTENDED_WAGE_CALCULATION_END_DATE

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

A TODO event is created for ${event_type} and ${entity_id} and id field ${id_field} checking ${key_to_check}
    Log  Verifying TODO event for event_type=${event_type} with entity_id=${entity_id} using id_field=${id_field} and checking if key ${key_to_check} exists
    ${event}=  Get Todo Events   client=${client}   event_type=${event_type}   entity_id=${entity_id}   id_field=${id_field}
    Should Not Be Empty   ${event}  msg=TODO event not found
    Log Dictionary   ${event}
    ${length}=  Get Length   ${event}[validationErrors]
    Should Be True   ${length} > 0
    Should Contain   ${event}[validationErrors][0][valueByKey]   ${key_to_check}  msg=The TODO event does not contain the expected key ${key_to_check} in the validation errors