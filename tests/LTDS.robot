*** Settings ***
Documentation  These are the test around Fiscal
Resource       resources/wages.resource

Library  resources.test_helpers_ltds

*** Variables ***
${client}
${company_details}

*** Test Cases ***
Verify that when I create a basic WHITE_COLAR agreement the LTDS event is generated
    [Tags]  WhiteCollar   LTDS
    Given I create a company, an employee and a white collar contract
    When I finalize the wages for the employee
    And I search for the wage declarations for ${result}[company][company_ess_reference]
    Then I can get the details of the wage declaration
    And The data in the event is correct

*** Keywords ***
I create a company, an employee and a white collar contract
    ${wage_period_end_date}=  Get Date  day=31  month=1
    ${c}=  Create Base Setup  
    ...    client=${client}
    ...    prefix=ltds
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
    Set Test Variable  ${wage_period_end_date}   ${wage_period_end_date}
    Set Test Variable  ${company_details}   ${result}[company]

I search for the wage declarations for ${company_ess_ref}
    ${result}=  Get All Wage Declarations
    ...    client=${client}
    ...    company_ess_ref=${company_ess_ref}
    Log Dictionary  ${result}
    ${length}=  Get Length  ${result}[content]
    Should Not Be Equal As Integers   ${length}  0   msg="No wage declaration found in WGRS for company: ${company_ess_ref}"
    Set Test Variable  ${wage_result}   ${result}[content][0]

I can get the details of the wage declaration
    ${result}=   Get Wage Declaration Detail  client=${client}   wage_calulation_id=${wage_result}[id]
    Log Dictionary  ${result}
    ${length}=  Get Length  ${result}
    Should Be True  ${length}>0  msg=No details found
    Set Test Variable  ${event_result}  ${result}

The data in the event is correct
    Should Not Be Empty  ${event_result}[enterprise]  msg=The required part: enterprise is empty
    Should Be Equal   ${event_result}[enterprise][enterpriseNumber]   ${company_details}[company_number]
    Should Not Be Empty  ${event_result}[fiscalFeatures]  msg=The required part: fiscalFeatures is empty
    Should Not Be Empty  ${event_result}[identifyingSocialFeatures]  msg=The required part: identifyingSocialFeatures is empty
