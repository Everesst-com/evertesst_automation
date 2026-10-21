*** Settings ***
Documentation  These are the test around Fiscal
Resource       resources/wages.resource
Resource       resources/pulsar.resource

Test Setup  Pulsar cleanup
Test Teardown  Close Pulsar Client  ${pulsar_client}

*** Keywords ***


*** Test Cases ***
Verify that all the Fiscal related events are generated
    [Tags]  Fiscal  Pulsar
    Given I create a company, an employee and a white collar contract for that employee starting 2025
    When I finalize the wages for the employee until 2025
    Then The pulsar FiscalSlipForPersonCreatedPublicEvent events should contain data for the person with reference ${result}[person][person_ess_reference]
    And The pulsar IndividualAccountCreatedPublicEvent events should contain data for the person with reference ${result}[person][person_ess_reference]


*** Keywords ***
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

I finalize the wages for the employee until ${year}
    ${wage_period_end_date}=  Get Date  year=${year}  month=12  day=31
    Set Test Variable  ${wage_period_end_date}  ${wage_period_end_date}
    I finalize the wages for the employee