*** Settings ***
Documentation  These are the test around Fiscal
Resource       resources/wages.resource
Resource       resources/pulsar.resource

Test Setup  Close all FinProf months
Test Teardown  Close Pulsar Client  ${pulsar_client}

Library  resources.test_helpers_fiscal

*** Variables ***
${fiscal_bundles}

*** Test Cases ***
Verify that all the Fiscal related events are generated for the previous year for a strucural agreement
    [Tags]  Fiscal  Pulsar  WhiteCollar  C_15613  IndividualAccountCreated
    Given I create a company, an employee and a white collar contract for that employee starting 2025
    And I add the reimbursement with code 510 and amount 200 in year 2025
    And I add stock options to the contract for the amount of 250 in year 2025
    When I finalize the wages for the employee until 2025
    And I process the Individual account for the year 2025
    And The pulsar IndividualAccountCreatedPublicEvent event should contain data with reference ${result}[company][company_id]
    And The IndividualAccountCreatedPublicEvent payload should contain the fields subtotals, grossInCash, grossInKind, grossTotal
    Then I reassign the period from 2026 to 2025

Verify that all the Fiscal related events are generated for the previous year for a managing director
    [Tags]  Fiscal  Pulsar  ManagingDirector  C_15614  IndividualAccountCreated
    Given I create a company, an employee and an agreement for a managing director starting in 2025
    And I add the reimbursement with code 510 and amount 200 in year 2025
    And I add stock options to the contract for the amount of 250 in year 2025
    When I finalize the wages for the employee until 2025
    And I process the Individual account for the year 2025
    Then I reassign the period from 2026 to 2025

Verify that all the Fiscal related events are generated for the previous year for a blue collar agreement
    [Tags]  Fiscal  Pulsar  BlueColar  C_15615  IndividualAccountCreated
    Given I create a company, an employee and a blue collar agreement starting in 2025
    And I add the reimbursement with code 510 and amount 200 in year 2025
    And I add stock options to the contract for the amount of 250 in year 2025
    When I finalize the wages for the employee until 2025
    And I process the Individual account for the year 2025
    And The pulsar IndividualAccountCreatedPublicEvent event should contain data with reference ${result}[company][company_id]
    And The IndividualAccountCreatedPublicEvent payload should contain the fields subtotals, grossInCash, grossInKind, grossTotal
    Then I reassign the period from 2026 to 2025

Verify that all the Fiscal related events are generated for the previous year for a sales representative agreement
    [Tags]  Fiscal  Pulsar  SalesRepresentative  C_16543  IndividualAccountCreated
    Given I create a company, an employee and an agreement and sales representative flag set to true starting in 2025
    And I add the reimbursement with code 510 and amount 200 in year 2025
    And I add stock options to the contract for the amount of 250 in year 2025
    When I finalize the wages for the employee until 2025
    And I process the Individual account for the year 2025
    And The pulsar IndividualAccountCreatedPublicEvent event should contain data with reference ${result}[company][company_id]
    And The IndividualAccountCreatedPublicEvent payload should contain the fields subtotals, grossInCash, grossInKind, grossTotal
    Then I reassign the period from 2026 to 2025

*** Keywords ***
Close all FinProf months
    Pulsar cleanup
    Get all bundles

Get all bundles
    #${bundles}=  Get FinProf Declaratons
    #...   client=${client}
    #...   status=ACCEPTED
    #Log List  ${bundles}[content]
    #${Lenght}=  Get Length  ${bundles}[content]
    #Set Test Variable  ${fiscal_bundles}   ${bundles}[content]
    ${start_date}=  Get Date  year=2025  month=1  day=1
    ${end_date}=  Get Date  months=-1
    Close All Finprof Periods  client=${client}  start_date=${start_date}   end_date=${end_date}
    
I create a company, an employee and a white collar contract for that employee starting ${year}
    ${start_date}=  Get Date  year=${year}   month=1   day=1
    ${c}=  Create Base Setup  
    ...    client=${client}
    ...    prefix=fin
    ...    start_date=${start_date}
    ...    company_end_date=${EMPTY}
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Set Test Variable    ${start_date}   ${c}[2]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[person][person_id]
    Should Not Be Empty  ${result}[company][company_id]
    Should Not Be Empty  ${result}[agreement][agreement_id]
    Set Test Variable  ${start_date}  ${start_date}

I create a company, an employee and an agreement for a managing director starting in ${year}
    ${start_date}=  Get Date  year=${year}   month=1   day=1
    ${random_car_reference}=    Random Car Reference
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=mdfin
    ...    agreement_type=managing_director
    ...    start_date=${start_date}
    ...    with_company_car=True   
    ...    company_car_ess_reference=${random_car_reference}
    ...    fuel_type=DIESEL
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Set Test Variable    ${start_date}   ${c}[2]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[person][person_id]
    Should Not Be Empty  ${result}[company][company_id]
    Should Not Be Empty  ${result}[agreement][agreement_id]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty

I create a company, an employee and a blue collar agreement starting in ${year}
    ${start_date}=  Get Date  year=${year}   month=1   day=1
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=bfis
    ...    nature_of_work=BLUE_COLLAR
    ...    company_end_date=${EMPTY}
    ...    start_date=${start_date}
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Set Test Variable    ${start_date}   ${c}[2]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[person][person_id]
    Should Not Be Empty  ${result}[company][company_id]
    Should Not Be Empty  ${result}[agreement][agreement_id]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty

I create a company, an employee and an agreement and sales representative flag set to true starting in ${year}
    ${start_date}=  Get Date  year=${year}   month=1   day=1
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=evt
    ...    sales_representative=True
    ...    start_date=${start_date}
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Set Test Variable    ${start_date}   ${c}[2]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty

I add the reimbursement with code ${code} and amount ${amount} in year ${year}
    ${start_date}  Get Date  month=1  day=1  year=${year}
    ${reimbursement_result}=    Create Reimbursement for agreement
    ...    client=${client}
    ...    setup=${result}
    ...    reimbursement_code=${code}    amount=${amount}  start_date=${start_date}   end_date=${None}
    Should Not Be Empty   ${reimbursement_result}  msg=Failed to create reimbursement with code ${code} for the agreement

I add stock options to the contract for the amount of ${value} in year ${year}
    ${stock_date}=  Get Date  month=1  day=1  year=${year}
    ${r}=  Set Stock Options  client=${client}  setup=${result}   calculationDate=${stock_date}   value=${value}  taxWithholdingAtSource=55  valuatedPercentage=9
    Should Be Equal As Integers  ${r.status}   204

I finalize the wages for the employee until ${year}
    ${wage_period_end_date}=  Get Date  year=${year}  month=12  day=31
    Set Test Variable  ${wage_period_end_date}  ${wage_period_end_date}
    I finalize the wages for the employee

I reassign the period from ${yearfrom} to ${yearuntil}
    ${result}=  Belcotax Reasign Company
    ...    client=${client}
    ...    setup=${result}
    ...    designatedFiscalYear=${yearuntil}
    ...    originalFiscalYear=${yearfrom}
    Should Be Equal As Integers   ${result.status}  204

I process the Individual account for the year ${year}
    ${r}=   Trigger Individual Account  client=${client}  calendar_year=${year}
    Should Be Equal As Integers   ${r.status}  200
    ${r}=   Trigger Individual Account  client=${client}  calendar_year=${year}
    Should Be Equal As Integers   ${r.status}  200