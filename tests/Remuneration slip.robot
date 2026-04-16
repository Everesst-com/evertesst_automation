*** Settings ***
Documentation     Tests for Remuneration slip.
Library    resources/test_helpers.py
Library    resources/test_helpers_wages.py
Library    libraries/wage-document.py
Library    Collections

*** Variables ***
${client}
${result}
${factory}
${start_date}
${wage_result}
${wage_validation_end_date}

*** Test Cases ***
Verify that when I have a contract for a managing director the Remuneration slip event is generated
    [Documentation]  We want to check if the Remuneration slip is generated for a Managing director contract
    [Tags]  C_7236  ManagingDirector  RemunerationSlip
    Given I have a company and an employee with a managing director contract
    When I finalize the wages for the managing director
    Then The remuneration slip event should be generated

Verify that when I have a contract for a managing director with a company car the Remuneration slip event is generated
    [Documentation]  We want to check if the Remuneration slip is generated for a Managing director contract with a company car
    [Tags]  C_7237  ManagingDirector  RemunerationSlip
    Given I have a company and an employee with a managing director contract with a company car
    When I finalize the wages for the managing director
    Then The remuneration slip event should be generated

*** Keywords ***
I have a company and an employee with a managing director contract
    ${c}=    Create Base Setup  client=${client}  prefix=mdtst   agreement_type=managing_director
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable    ${start_date}   ${c}[2]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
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
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty

I finalize the wages for the managing director
    ${wage_validation_end_date}=  Get Date  month=1  day=31
    ${r}=  Complete Wage Calculation  factory=${factory}  setup=${result}
    ...    start_date=${start_date}  end_date=${wage_validation_end_date}
    Log Dictionary  ${r}
    Should Not Be Empty  ${r}  msg=The wage finalization result should not be empty
    Set Suite Variable  ${wage_result}  ${r}

The remuneration slip event should be generated
    ${events}=  Get Public Event For Reference  client=${client}
    ...    event_name=remuneration-slip-v2  reference=${result}[person][ssin]
    Should Not Be Empty  ${events}  msg=The public event for the payment slip should be generated
    FOR    ${event}    IN    @{events}
        Log Dictionary  ${event}
        Log Dictionary  ${event}[companyInformation]
        Log Dictionary  ${event}[managingDirectorAgreementInformation]
        Log Dictionary  ${event}[paymentInformation]
        Log Dictionary  ${event}[personInformation]
    END