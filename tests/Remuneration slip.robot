*** Settings ***
Documentation     Tests for Remuneration slip.
Resource   tests/resources/pulsar.resource

Test Setup  Pulsar cleanup
Test Teardown  Close Pulsar Client  ${pulsar_client}

Library    resources/test_helpers.py
Library    resources/test_helpers_wages.py
Library    libraries/wage-document.py

*** Variables ***
${client}
${pulsar_client}
${report_created}
${result}
${factory}
${events}
${start_date}
${wage_result}
${wage_validation_end_date}
${reimbursement_code}

*** Test Cases ***
Verify that when I have a contract for a managing director the Remuneration slip event is generated
    [Documentation]  We want to check if the Remuneration slip is generated for a Managing director contract
    [Tags]  C_7236  ManagingDirector  RemunerationSlip  Pulsar  PYP-5058
    Given I have a company and an employee with a managing director contract
    When I finalize the wages for the managing director
    Then The pulsar RemunerationSlipCreatedPublicEvent events should contain data for the person with reference ${result}[person][ssin]
    And The remuneration slip contains the correct code 205
    And The remuneration slip contains the correct code 591
    And The RemunerationSlipCreatedPublicEvent payload should contain the fields agreementId, personId, companyId, wageFinalizationId
    And The RemunerationSlipCreatedPublicEvent payload field finalizationDateTime should be in ISO-8601 notation
    And The RemunerationSlipCreatedPublicEvent payload field creationDateTime should be in ISO-8601 notation
    And The RemunerationSlipCreatedPublicEvent payload should not contain the field subtotals, grossInCash, grossInKind, grossTotal

Verify that when I have a contract for a managing director with a company car the Remuneration slip event is generated
    [Documentation]  We want to check if the Remuneration slip is generated for a Managing director contract with a company car
    [Tags]  C_7237  ManagingDirector  RemunerationSlip  Pulsar  PYP-5058
    Given I have a company and an employee with a managing director contract with a company car
    When I finalize the wages for the managing director
    Then The pulsar RemunerationSlipCreatedPublicEvent events should contain data for the person with reference ${result}[person][ssin]
    And The remuneration slip contains the correct code 205
    And The remuneration slip contains the correct code 591
    And The remuneration slip contains the correct code 381
    And The RemunerationSlipCreatedPublicEvent payload should contain the fields agreementId, personId, companyId, wageFinalizationId
    And The RemunerationSlipCreatedPublicEvent payload field finalizationDateTime should be in ISO-8601 notation
    And The RemunerationSlipCreatedPublicEvent payload field creationDateTime should be in ISO-8601 notation
    And The RemunerationSlipCreatedPublicEvent payload should not contain the field subtotals, grossInCash, grossInKind, grossTotal

Verify that the remuneration slip contains the correct Reimbursement
    [Documentation]    Verify that the remuneration slip contains the correct reimbursement.
    [Tags]  C_8669  RemunerationSlip  Reimbursement  Pulsar  PYP-5058
    Given I have a company and an employee with a managing director contract
    When I add the reimbursement with code 510 and amount 10
    When I finalize the wages for the managing director
    Then The pulsar RemunerationSlipCreatedPublicEvent events should contain data for the person with reference ${result}[person][ssin]
    And The remuneration slip contains the correct code ${reimbursement_code}
    And The remuneration slip contains the correct code 205
    And The remuneration slip contains the correct code 591
    And The RemunerationSlipCreatedPublicEvent payload should contain the fields agreementId, personId, companyId, wageFinalizationId
    And The RemunerationSlipCreatedPublicEvent payload field finalizationDateTime should be in ISO-8601 notation
    And The RemunerationSlipCreatedPublicEvent payload field creationDateTime should be in ISO-8601 notation
    And The RemunerationSlipCreatedPublicEvent payload should not contain the field subtotals, grossInCash, grossInKind, grossTotal

Verify that the remuneration slip contains the correct Stock Options
    [Documentation]    Verify that the remuneration slip contains the correct stock options.
    [Tags]  C_12214  RemunerationSlip  StockOptions  Pulsar  PYP-5058
    Given I have a company and an employee with a managing director contract
    And I add stock options to the contract for the amount of 1000
    When I finalize the wages for the managing director
    Then The pulsar RemunerationSlipCreatedPublicEvent events should contain data for the person with reference ${result}[person][ssin]
    And The remuneration slip contains the correct code 205
    And The remuneration slip contains the correct code 591
    And The RemunerationSlipCreatedPublicEvent payload should contain the fields agreementId, personId, companyId, wageFinalizationId
    And The RemunerationSlipCreatedPublicEvent payload field finalizationDateTime should be in ISO-8601 notation
    And The RemunerationSlipCreatedPublicEvent payload field creationDateTime should be in ISO-8601 notation
    And The RemunerationSlipCreatedPublicEvent payload should not contain the field subtotals, grossInCash, grossInKind, grossTotal

*** Keywords ***
I have a company and an employee with a managing director contract
    ${c}=    Create Base Setup  client=${client}  prefix=mdtst   agreement_type=managing_director
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable    ${start_date}   ${c}[2]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty

I have a company and an employee with a managing director contract with a company car
    ${random_car_reference}=    Random Car Reference
    ${c}=    Create Base Setup  client=${client}  prefix=mdtst   
    ...    agreement_type=managing_director   with_company_car=True   
    ...    company_car_ess_reference=${random_car_reference}   fuel_type=DIESEL
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable    ${start_date}   ${c}[2]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty

I add the reimbursement with code ${code} and amount ${amount}
    ${reimbursement_result}=    Create Reimbursement for agreement
    ...    client=${client}
    ...    setup=${result}
    ...    reimbursement_code=${code}    amount=${amount}  start_date=${start_date}   end_date=${None}
    Should Not Be Empty   ${reimbursement_result}  msg=Failed to create reimbursement with code ${code} for the agreement
    Set Suite Variable  ${reimbursement_code}  ${code}

I finalize the wages for the managing director
    ${wage_validation_end_date}=  Get Date  month=1  day=31
    ${r}=  Complete Wage Calculation  factory=${factory}  setup=${result}
    ...    start_date=${start_date}  end_date=${wage_validation_end_date}
    Log Dictionary  ${r}
    Should Not Be Empty  ${r}  msg=The wage finalization result should not be empty
    Set Suite Variable  ${wage_result}  ${r}

I add stock options to the contract for the amount of ${value}
    ${stock_date}=  Get Date  month=1  day=1
    ${r}=  Set Stock Options  client=${client}  setup=${result}   calculationDate=${stock_date}   value=${value}  taxWithholdingAtSource=55  valuatedPercentage=9
    Should Be Equal As Integers  ${r.status}   204

The remuneration slip contains the correct code ${code}
    FOR    ${event}    IN    @{events}
        Log Dictionary  ${event}
        ${length}=    Get Length   ${code}
        IF   ${length} == 3
            ${code}=    Set Variable    0${code}
        END

        ${result}=  Find In Dictionary  dictionary=${event}  searchString=${code}
        ${length}=  Get Length  ${result}
        Should Be True   ${length} > 0  msg="The reimbursement with code ${code} can not be found in the public event"
    END