*** Settings ***
Documentation     Test for the todos functionality regarding managing director agreements.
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
*** test cases ***
Verify that there will be a TODO when there is an invalid paid expense definition
    [Documentation]    Verify that a TODO is created when there is an invalid paid expense definition.
    [Tags]  C_5803  TODO   EmployerEmployeeService    ManagingDirector
    [Setup]
    Pulsar cleanup
    Given I have created a company and a agreement for a managing director
    When I set an invalid paid expense definition for the company car
    Then A TODO event is created
    And The TODO event contains the correct error definition
    And The pulsar TODO event is created for PaidExpensesValidatedPublicEvent and ${agreement_reference} checking DEFINITION

Verify that there will be a TODO when there is an invalid imposed wage element base amount
    [Documentation]    Verify that a TODO is created when there is an invalid imposed wage element.
    [Tags]    C_5804  TODO   EmployerEmployeeService    ManagingDirector  Regression
    [Setup]
    Pulsar cleanup
    Given I have created a company and a agreement for a managing director
    When I set an invalid imposed wage element for the managing director
    Then A TODO event is created
    And The TODO event contains the correct error base amount
    And The pulsar TODO event is created for ImposedGrossWageElementsValidatedPublicEvent and ${agreement_reference} checking BASE_AMOUNT

Verify that there will be a TODO when there is an invalid stock option definition
    [Documentation]    Verify that a TODO is created when there is an invalid stock option definition.
    [Tags]  C_5805   TODO   EmployerEmployeeService    ManagingDirector
    [Setup]
    Pulsar cleanup
    Given I have created a company and a agreement for a managing director
    When I set an invalid stock option definition for the managing director
    Then A TODO event is created
    And The TODO event contains the correct error stock option definition
    And The pulsar TODO event is created for FinancialProductsValidatedPublicEvent and ${agreement_reference} checking STOCK_OPTION_VALUATED_PERCENTAGE

Verify that there will be a TODO when there is an invalid wage advances amount
    [Documentation]    Verify that a TODO is created when there is an invalid stock option definition.
    [Tags]  C_5806   TODO   EmployerEmployeeService    ManagingDirector
    [Setup]
    Pulsar cleanup
    Given I have created a company and a agreement for a managing director
    When I set an invalid wage advances amount for the managing director
    Then A TODO event is created
    And The TODO event contains the correct error wage advances amount
    And The pulsar TODO event is created for ImposedWageAdvancesValidatedPublicEvent and ${agreement_reference} checking AMOUNT

Verify that there will be a TODO when there is an invalid reimbursement definition
    [Documentation]    Verify that a TODO is created when there is an invalid reimbursement definition.
    [Tags]  C_5807   TODO   EmployerEmployeeService    ManagingDirector
    [Setup]
    Pulsar cleanup
    Given I have created a company and a agreement for a managing director
    When I set an invalid reimbursement definition for the managing director
    Then A TODO event is created
    And The TODO event contains the correct error reimbursement definition
    And The pulsar TODO event is created for ReimbursementsValidatedPublicEvent and ${agreement_reference} checking DEFINITION

Verify that there will be a TODO when there is an invalid payment information
    [Documentation]    Verify that a TODO is created when there is an invalid payment information.
    [Tags]  C_5808  TODO   EmployerEmployeeService    ManagingDirector
    [Setup]
    Pulsar cleanup
    Given I have created a company and a agreement for a managing director
    When I set an invalid payment method for the managing director
    Then A TODO event is created
    And The TODO event contains the correct error payment method
    And The pulsar TODO event is created for ManagingDirectorAgreementValidatedPublicEvent and ${agreement_reference} checking PERSON_BANK_ACCOUNT_BIC

Verify that there will be a TODO when there is an invalid imposed net amount
    [Documentation]    Verify that a TODO is created when there is an invalid imposed net amount.
    [Tags]  C_5809   TODO   EmployerEmployeeService    ManagingDirector
    [Setup]
    Pulsar cleanup
    Given I have created a company and a agreement for a managing director
    When I set an invalid imposed net amount for the managing director
    Then A TODO event is created
    And The TODO event contains the correct error amount
    And The pulsar TODO event is created for ImposedNetAmountsValidatedPublicEvent and ${agreement_reference} checking AMOUNT
Verify that there will be a TODO when there is an invalid imposed tax withholdings amount
    [Documentation]    Verify that a TODO is created when there is an invalid imposed tax withholdings amount.
    [Tags]   C_5810   TODO   EmployerEmployeeService    ManagingDirector
    [Setup]
    Pulsar cleanup
    Given I have created a company and a agreement for a managing director
    When I set an invalid imposed tax withholdings amount for the managing director
    Then A TODO event is created
    And The TODO event contains the correct error amount
    And The pulsar TODO event is created for ImposedTaxWithholdingsValidatedPublicEvent and ${agreement_reference} checking AMOUNT

Verify that there will be a TODO when there is an invalid extended wage calculation end date
    [Documentation]    Verify that a TODO is created when there is an invalid extended wage calculation end date.
    [Tags]  C_5811   TODO   EmployerEmployeeService    ManagingDirector
    [Setup]
    Pulsar cleanup
    Given I have created a company and a agreement for a managing director
    When I set an invalid extended wage calculation end date for the managing director
    Then A TODO event is created
    And The TODO event contains the correct error extended wage calculation end date
    And The pulsar TODO event is created for ExtendedWageCalculationEndDateValidatedPublicEvent and ${agreement_reference} checking EXTENDED_WAGE_CALCULATION_END_DATE

*** Keywords ***
Pulsar cleanup
    Clean up  env=${ENV}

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
    ${event}=   Get Todo event For Company   client=${client}   company_id=${setup}[company][company_id]
    Log List   ${event}
    Should not be empty   ${event}  msg=TODO event not found for the company
    Set Suite Variable   ${events}   ${event}

The TODO event contains the correct error ${error_to_check}
    ${event}=  Find Todo Event For Company  todo_events=${events}   company_ess_reference=${setup}[company][company_ess_reference]   error_to_check=${error_to_check}
    Should Not Be Empty   ${event}  msg=TODO event with the expected error ${error_to_check} not found
    Log Dictionary   ${event}

The pulsar TODO event is created for ${event_type} and ${entity_id} checking ${key_to_check}
    ${events}=  Pulsar Event Reader For Ess Ref  env=${ENV}  event_name=${event_type}  ess_reference=${entity_id}
    ${length}=  Get Length  ${events}
    Should Be True   ${length} > 0  msg=f"No todo item found for ${event_type} and key: ${entity_id}"
    FOR    ${event}    IN    @{events}
        Log Dictionary  ${event}
        ${result}=  Find In Dictionary  dictionary=${event}  searchString=${event_type}
        ${length}=  Get Length  ${result}
        Should Be True  ${length}>0  msg="No message found with type: ${event_type}"
        Should Contain   ${event}[validationErrors][0][valueByKey]   ${key_to_check}   msg=The TODO event does not contain the expected key ${key_to_check} in the validation errors
    END