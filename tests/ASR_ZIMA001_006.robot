*** Settings ***
Documentation    Testing for the ZIMA001 are triggered correctly in ASR.
Resource       resources/wages.resource
Library        resources/test_helpers_asr.py
Library        ExceptionTracebackListener.py   ${report_created}   ERROR

*** Variables ***
${client}
${report_created} 
${factory}
${result}
${wage_period_end_date}
${wage_results}
${start_of_illness}
${start_date}
${end_date}
${next_month}

*** Test Cases ***
Verify that the ZIMA001 is triggered correctly for a illness
    [Tags]  C_6262  ASR   ZIMA001   WhiteCollar  Regression
    Given I have a company, a contract and an agreement in place
    And I add a performance with code ILLNESS
    When I recalculate the wage
    Then I finalize the wages for the employee
    And The Social risk declaration should contain the ZIMA001 with the risk 001
    Then I finalize the wages of the next month for the employee
    And The Social risk declaration should contain the ZIMA006 with the risk 001

Verify that the ZIMA001 is triggered correctly for a maternity leave
    [Tags]  C_6263  ASR   ZIMA001   WhiteCollar  Regression
    Given I have a company, a contract and an agreement in place
    And I add a performance with code MATERNITY_LEAVE
    When I recalculate the wage
    Then I finalize the wages for the employee
    And The Social risk declaration should contain the ZIMA001 with the risk 002
    Then I finalize the wages of the next month for the employee
    And The Social risk declaration should contain the ZIMA006 with the risk 001

Verify that the ZIMA001 is triggered correctly for a private accident
    [Tags]  C_14871  ASR   ZIMA001   WhiteCollar  Regression
    Given I have a company, a contract and an agreement in place
    And I add a performance with code PRIVATE_ACCIDENT
    When I recalculate the wage
    Then I finalize the wages for the employee
    And The Social risk declaration should contain the ZIMA001 with the risk 003
    Then I finalize the wages of the next month for the employee
    And The Social risk declaration should contain the ZIMA006 with the risk 001

Verify that the ZIMA001 is triggered correctly for a person with a sales representative flag set to true
    [Documentation]  This test will test if when a person has the sales representative flag set to true the ZIMA001 is triggered with the risk 001
    [Tags]  C_14851  ASR   ZIMA001   WhiteCollar  Regression   salesRepresentative
    Given I have created a company, an employee and an agreement and sales representative flag set to true
    And I add a performance with code ILLNESS
    When I recalculate the wage
    Then I finalize the wages for the employee
    And The Social risk declaration should contain the ZIMA001 with the risk 001
    Then I finalize the wages of the next month for the employee
    And The Social risk declaration should contain the ZIMA006 with the risk 001

Verify that the ZIMA001 is triggered correctly for a person with a sales representative flag set to true and private accident
    [Documentation]  This test will test if when a person has the sales representative flag set to true the ZIMA001 is triggered with the risk 001
    [Tags]  C_14872  ASR   ZIMA001   WhiteCollar  Regression   salesRepresentative
    Given I have created a company, an employee and an agreement and sales representative flag set to true
    And I add a performance with code PRIVATE_ACCIDENT
    When I recalculate the wage
    Then I finalize the wages for the employee
    And The Social risk declaration should contain the ZIMA001 with the risk 001
    Then I finalize the wages of the next month for the employee
    And The Social risk declaration should contain the ZIMA006 with the risk 001

*** Keywords ***
I have a company, a contract and an agreement in place
    ${dates}=  Get Performance Period
    Set Test Variable  ${start_date}  ${dates}[0]
    Set Test Variable  ${end_date}    ${dates}[1]
    Set Test Variable  ${next_month}  ${dates}[2]
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=ztst
    ...    start_date=${start_date}  end_date=${EMPTY}
    ...    wage_validation_end_date=${end_date}
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[wage_validation][results][0]

I have created a company, an employee and an agreement and sales representative flag set to true
    ${dates}=  Get Performance Period
    Set Test Variable  ${start_date}  ${dates}[0]
    Set Test Variable  ${end_date}    ${dates}[1]
    Set Test Variable  ${next_month}  ${dates}[2]
    ${agreement_end_date}=  test_helpers.Get Date    month=10   day=15
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=ztst
    ...    sales_representative=True
    ...    start_date=${dates}[3]
    ...    end_date=${EMPTY}
    ...    wage_validation_end_date=${end_date}
    ...    agreement_start_date=${dates}[3]
    ...    agreement_end_date=${agreement_end_date}
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty
    Set Test Variable  ${wage_period_end_date}  ${end_date}

I add a performance with code ${code}
    ${r}=  Add Performance For Agreement   factory=${factory}
    ...    agreement_id=${result}[agreement][agreement_id]  
    ...    code=${code}  start_date=${start_date}  end_date=${end_date}   hours=8
    Log Dictionary  ${r}
    Should Not Be Empty  ${r}
    Set Test Variable  ${start_of_illness}  ${start_date}
    ${wage_period_end_date}=  Get End Of Month  ${start_of_illness}
    Set Test Variable  ${wage_period_end_date}  ${wage_period_end_date}

I finalize the wages of the next month for the employee
    Set Test Variable  ${wage_period_end_date}  ${next_month}
    I finalize the wages for the employee

The Social risk declaration should contain the ZIMA001 with the risk ${sub_risk}
    ${event}=  Get Declaration Result  client=${client}   person_ssin=${result}[person][ssin]  company_ess_ref=${result}[company][company_ess_reference]
    Should Not Be Empty  ${event}
    Log Dictionary  ${event}
    ${ZIMA001}=  Find In Dictionary  dictionary=${event}   searchString=ZIMA001
    ${length}=  Get Length  ${ZIMA001}
    Should Be True  ${length} > 0   msg='ZIMA001 not found'
    ${sub}=   Find In Dictionary  dictionary=${event}  searchString=${sub_risk}
    ${length}=  Get Length  ${sub}
    Should Be True  ${length} > 0   msg=Sub risk ${sub_risk} not found in ZIMA001 event

The Social risk declaration should contain the ZIMA006 with the risk ${sub_risk}
    ${event}=  Get Declaration Result  client=${client}   person_ssin=${result}[person][ssin]  company_ess_ref=${result}[company][company_ess_reference]
    Should Not Be Empty  ${event}
    Log Dictionary  ${event}
    ${ZIMA006}=  Find In Dictionary  dictionary=${event}   searchString=ZIMA006
    ${length}=  Get Length  ${ZIMA006}
    Should Be True  ${length} > 0   msg='ZIMA006 not found'
    ${sub}=   Find In Dictionary  dictionary=${event}  searchString=${sub_risk}
    ${length}=  Get Length  ${sub}
    Should Be True  ${length} > 0   msg=Sub risk ${sub_risk} not found in ZIMA006 event