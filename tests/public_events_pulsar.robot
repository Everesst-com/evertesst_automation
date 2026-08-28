*** Settings ***
Library    resources/api/pulsar/pulsar_collect.py
Library    resources/test_helpers.py
Library    utils/json_helpers.py
Library    Collections

*** Variables ***
${client}
${ENV}
${pulsar_client}
${result}

*** Variables ***
${factory}
*** test cases ***
I can get pulsar events
    [Documentation]
    [Tags]  WIP
    Given I get a list of all pulsar events for reference ${EMPTY}

I can create a new agreement
    [Documentation]
    [Tags]  WIP
    Given I create a company, an employee and a white collar contract for that employee 
    Then I can create a new agreement for the same employee and company

*** Keywords ***
I get a list of all pulsar events for reference ${reference}
    ${events}=  Collect All Events  env=${ENV}  search_ref=${reference}
    Log List  ${events}

I create a company, an employee and a white collar contract for that employee
    ${start_date}=  Get Date  day=1  month=1
    ${end_date}=  Get Date  day=31  month=5
    ${c}=  Create Base Setup  client=${client}
    ...    prefix=evt
    ...    start_date=${start_date}
    ...    end_date=${end_date}
    ...    agreement_end_date=${end_date}
    ...    company_end_date=${EMPTY}
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable    ${start_date}   ${c}[2]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]

I can create a new agreement for the same employee and company
    ${start_date}=  Get Date  day=2  month=6
    ${result}=  Start New Agreement
    ...    factory=${factory}
    ...    agreement_ess_ref=${result}[agreement][agreement_ess_reference]
    ...    start_date=${start_date}
    Log Dictionary  ${result}