*** Settings ***
Documentation     Tests around wages with scales

Resource   tests/resources/pulsar.resource
Resource   tests/resources/wages.resource

Library    resources/utils/json_helpers.py

Test Setup  Pulsar cleanup
Test Teardown  Close Pulsar Client  ${pulsar_client}

*** Variables ***
${Old_wage_data}

*** Test Cases ***
Verify that when I have a wage scale CAT 1 the calcualtion is done correctly
    [Documentation]  This test verifies that when I have a wage scale CAT 1 is calculated correctly.
    [Tags]  C_12346   wage_scale  pulsar
    Given I have created a company, an employee and an agreement for the Joint committee 313 with wage scale CAT 1
    And The pulsar WageCalculationCalculatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    ...    timeout_milliseconds=800  timeout_seconds=10  break_on_first_occurrence=${True}
    And The wage calclation contains the correct wage scale CAT 1
    And I keep the old wage info
    When I change the seniority date on the contract
    And I wait for the wage calculation
    And The pulsar WageCalculationCalculatedPublicEvent events should contain data for the company with reference ${wage_calculation_id}
    ...    timeout_milliseconds=800  timeout_seconds=10  break_on_first_occurrence=${True}
    Then The wage calclation contains the correct wage scale CAT 1
    And I compare the old wage with the new one

Verify that when I have a wage scale CAT 2 the calculation is done correctly
    [Documentation]  This test verifies that when I have a wage scale CAT 2 is calculated correctly.
    [Tags]  C_12347   wage_scale  pulsar
    Given I have created a company, an employee and an agreement for the Joint committee 313 with wage scale CAT 2
    And The pulsar WageCalculationCalculatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    ...    timeout_milliseconds=800  timeout_seconds=10  break_on_first_occurrence=${True}
    And The wage calclation contains the correct wage scale CAT 2
    And I keep the old wage info
    When I change the seniority date on the contract
    And I wait for the wage calculation
    And The pulsar WageCalculationCalculatedPublicEvent events should contain data for the company with reference ${wage_calculation_id}
    ...    timeout_milliseconds=800  timeout_seconds=10  break_on_first_occurrence=${True}
    Then The wage calclation contains the correct wage scale CAT 2
    And I compare the old wage with the new one

Verify that when I have a wage scale PROVISOR the calculation is done correctly
    [Documentation]  This test verifies that when I have a wage scale PROVISOR is calculated correctly.
    [Tags]  C_12348   wage_scale  pulsar
    Given I have created a company, an employee and an agreement for the Joint committee 313 with wage scale PROVISOR
    And The pulsar WageCalculationCalculatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    ...    timeout_milliseconds=800  timeout_seconds=10  break_on_first_occurrence=${True}
    And The wage calclation contains the correct wage scale PROVISOR
    And I keep the old wage info
    When I change the seniority date on the contract
    And I wait for the wage calculation
    And The pulsar WageCalculationCalculatedPublicEvent events should contain data for the company with reference ${wage_calculation_id}
    ...    timeout_milliseconds=800  timeout_seconds=10  break_on_first_occurrence=${True}
    Then The wage calclation contains the correct wage scale PROVISOR
    And I compare the old wage with the new one

Verify that when I have a wage scale ADJUNCT the calculation is done correctly
    [Documentation]  This test verifies that when I have a wage scale ADJUNCT is calculated correctly.
    [Tags]  C_12349   wage_scale  pulsar
    Given I have created a company, an employee and an agreement for the Joint committee 313 with wage scale ADJUNCT
    And The pulsar WageCalculationCalculatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    ...    timeout_milliseconds=800  timeout_seconds=10  break_on_first_occurrence=${True}
    And The wage calclation contains the correct wage scale ADJUNCT
    And I keep the old wage info
    When I change the seniority date on the contract
    And I wait for the wage calculation
    And The pulsar WageCalculationCalculatedPublicEvent events should contain data for the company with reference ${wage_calculation_id}
    ...    timeout_milliseconds=800  timeout_seconds=10  break_on_first_occurrence=${True}
    Then The wage calclation contains the correct wage scale ADJUNCT
    And I compare the old wage with the new one

Verify that when I have a PC100 with a wage scale jc100 the calculation is done correctly
    [Tags]  C_12866   wage_scale  BlueCollar  pulsar
    Given I have created a company, an employee and a blue collar agreement for the Joint committee 100 with wage scale jc100
    When The pulsar WageCalculationCalculatedPublicEvent event should contain data with reference ${result}[company][company_ess_reference]  timeout_milliseconds=800
    Then The wage calclation contains the correct wage scale jc100

*** Keywords ***
I have created a company, an employee and an agreement for the Joint committee ${joint_committee} with wage scale ${wage_scale}
    ${start_date}=    Get Date   month=3   day=1
    ${wage_period_end_date}=    Get Date   month=3   day=31
    ${c}=    Create Base Setup
    ...    client=${client}
    ...    start_date=${start_date}
    ...    prefix=wstst
    ...    wage_validation_end_date=${wage_period_end_date}
    ...    joint_committee=${joint_committee}
    ...    wage_category_name=${wage_scale}
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Set Test Variable    ${start_date}   ${c}[2]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Log Dictionary  ${result}[wage_validation]
    Set Test Variable  ${wage_period_end_date}  ${wage_period_end_date}

I have created a company, an employee and a blue collar agreement for the Joint committee ${joint_committee} with wage scale ${wage_scale}
    ${start_date}=    Get Date   month=1   day=1
    ${wage_period_end_date}=    Get Date   month=1   day=31
    ${c}=    Create Base Setup
    ...    client=${client}
    ...    start_date=${start_date}
    ...    prefix=wstst
    ...    wage_validation_end_date=${wage_period_end_date}
    ...    joint_committee=${joint_committee}
    ...    wage_category_name=${wage_scale}
    ...    nature_of_work=BLUE_COLLAR
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Set Test Variable    ${start_date}   ${c}[2]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Log Dictionary  ${result}[wage_validation]
    Set Test Variable  ${wage_period_end_date}  ${wage_period_end_date}

I change the seniority date on the contract
    ${seniorityDate}=  Get Date  day=1  month=2  years=-1
    ${r}=  Change Seniority Date   client=${client}   setup=${result}   seniority_date=${seniorityDate}
    Should Be Equal As Integers  ${r.status}   204

The wage calclation contains the correct wage scale ${wage_scale}
    FOR  ${event}  IN  @{events}
        Log Dictionary  ${event}
        ${result}=  Find Object By Key Value  ${event}   target_key=wageCategoryName  target_value=${wage_scale}
        Should Not Be Empty  ${result}   msg=Wage scale ${wage_scale} not found in Wage calculation
        ${result}=  Find Object By Key Value  ${event}   target_key=definition  target_value=BASIC_WAGE
        Should Not Be Empty  ${result}  msg=BASIC_WAGE is not calculated
        Log List  ${event}[payload][wageConcepts]
    END

I keep the old wage info
    Log Dictionary  ${events}[0][payload][wageConcepts][0][wageElements][0]
    Set Suite Variable  ${Old_wage_data}   ${events}[0][payload][wageConcepts][0][wageElements][0][amount]

I compare the old wage with the new one
    Log Dictionary  ${events}[0][payload][wageConcepts][0][wageElements][0]
    Should Not Be Equal  ${Old_wage_data}   ${events}[0][payload][wageConcepts][0][wageElements][0][amount]