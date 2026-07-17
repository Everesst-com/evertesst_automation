*** Settings ***
Documentation    Test for the work bonus calculation.
Resource   tests/resources/pulsar.resource

Test Setup  Pulsar cleanup
Test Teardown  Close Pulsar Client  ${pulsar_client}
Library    resources/test_helpers.py
Library    resources/test_helpers_wages.py
Library    libraries/wage-document.py
Library    utils/workbonus_calculator.py
Library    utils/json_helpers.py
Library    ExceptionTracebackListener.py   ${report_created}   ERROR

*** Variables ***
${result}
${report_created}
${client}
${factory}
${start_date}
${nature_of_work}
${wage_result}
${wage}

*** Test Cases ***
Verify that the work bonus is calculated correctly for an employee with a low monthly wage
    [Documentation]    Verify that the work bonus is calculated correctly for an employee with a monthly wage.
    [Tags]  C_7238  WorkBonus  WhiteCollar  Pulsar
    Given I have an employee with a wage of PART_B_LOWER
    When I finalize the wages for the employee
    And The pulsar PayslipCreatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    Then The work bonus should be calculated correctly for the wage ${wage}

Verify that the work bonus is calculated correctly for an employee with a not so low monthly wage
    [Documentation]    Verify that the work bonus is calculated correctly for an employee.
    [Tags]  C_7239  WorkBonus  WhiteCollar  Pulsar
    Given I have an employee with a wage of PART_B_MIDDLE
    When I finalize the wages for the employee
    And The pulsar PayslipCreatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    Then The work bonus should be calculated correctly for the wage ${wage}

Verify that the work bonus is calculated correctly for an employee with a higher monthly wage
    [Documentation]    Verify that the work bonus is calculated correctly for an employee.
    [Tags]  C_7240  WorkBonus  WhiteCollar  Pulsar
    Given I have an employee with a wage of PART_A_MIDDLE
    When I finalize the wages for the employee
    And The pulsar PayslipCreatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    Then The work bonus should be calculated correctly for the wage ${wage}

Verify that the work bonus is calculated correctly for a Blue Collar employee with a very low hourly wage
    [Documentation]    Verify that the work bonus is calculated correctly for a Blue Collar employee with a very low hourly wage.
    [Tags]  C_7241  WorkBonus   BlueCollar  Pulsar
    Given I have a blue collar employee with a wage of PART_B_LOWER per hour
    When I finalize the wages for the employee
    And The pulsar PayslipCreatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    Then The work bonus should be calculated correctly for the wage ${wage}

Verify that the work bonus is calculated correctly for a Blue Collar employee with a low hourly wage 
    [Documentation]    Verify that the work bonus is calculated correctly for a Blue Collar employee.
    [Tags]  C_7242  WorkBonus   BlueCollar  Pulsar
    Given I have a blue collar employee with a wage of PART_B_MIDDLE per hour
    When I finalize the wages for the employee
    And The pulsar PayslipCreatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    Then The work bonus should be calculated correctly for the wage ${wage}

Verify that the work bonus is calculated correctly for a Blue Collar employee with a higher hourly wage
    [Documentation]    Verify that the work bonus is calculated correctly for a Blue Collar employee.
    [Tags]  C_7243  WorkBonus   BlueCollar  Pulsar
    Given I have a blue collar employee with a wage of PART_A_MIDDLE per hour
    When I finalize the wages for the employee
    And The pulsar PayslipCreatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    Then The work bonus should be calculated correctly for the wage ${wage}

*** Keywords ***
I have an employee with a wage of ${type_of_calculation}
    ${start_date}=  Get Date  month=1  day=1
    ${quarter}=  Determine Quarter  ${start_date}
    ${wage}=  Give Basic Wage  quarter=${quarter}  type_of_employment=WHITE_COLLAR  type_of_calculation=${type_of_calculation}
    ${c}=  Create Base Setup  client=${client}  prefix=stst  full_time_basic_wage=${wage}
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable    ${start_date}  ${c}[2]
    Set Suite Variable    ${nature_of_work}  WHITE_COLLAR
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty
    Set Test Variable  ${wage}  ${wage}

I have a blue collar employee with a wage of ${type_of_calculation} per hour
    ${start_date}=  Get Date  month=1  day=1
    ${quarter}=  Determine Quarter  ${start_date}
    ${wage}=  Give Basic Wage  quarter=${quarter}  type_of_employment=BLUE_COLLAR  type_of_calculation=${type_of_calculation}
    ${c}=  Create Base Setup  client=${client}  prefix=stst  full_time_basic_wage=${wage}  nature_of_work=BLUE_COLLAR
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable    ${start_date}  ${c}[2]
    Set Suite Variable    ${nature_of_work}  BLUE_COLLAR
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty    

I finalize the wages for the employee
    ${wage_validation_end_date}=  Get Date  month=1  day=31
    ${r}=  Complete Wage Calculation  factory=${factory}  setup=${result}  end_date=${wage_validation_end_date}  start_date=${start_date}
    Should Not Be Empty  ${r}   msg=Finalizing of the wage failed
    Log List  ${r}[periods_processed]
    Set Suite Variable  ${wage_result}  ${r}

The work bonus should be calculated correctly for the wage ${wage}
    Should Not Be Empty  ${events}
    FOR    ${event}    IN    @{events}
        Log Dictionary  ${event}[payload]
        IF  """${nature_of_work}""" == "BLUE_COLLAR"
            ${wage}=  Find Object By Key  obj=${event}[payload][subTotals][grossTotal]  target_key=total
        END
        Log List  ${event}[payload][subTotals][socialSecurityContributionsAndDeductions][wageElements]
        ${calculated_work_bonus}=  Calculate Work Bonus And Compare  basic_wage=${wage}
        ...    calculation_date=${start_date}   type_of_employment=${nature_of_work}
        ...    wageElements=${event}[payload][subTotals][socialSecurityContributionsAndDeductions][wageElements]
        Should Be True  ${calculated_work_bonus}  msg=The calculated work bonus does not match the expected value for the wage ${wage}
    END