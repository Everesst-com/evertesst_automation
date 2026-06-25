*** Settings ***
Documentation    Test for the work bonus calculation.
Library    resources/test_helpers.py
Library    resources/test_helpers_wages.py
Library    libraries/wage-document.py
Library    utils/workbonus_calculator.py
Library    utils/json_helpers.py
Library    ExceptionTracebackListener.py   ${report_created}   ERROR
Library    Collections

*** Variables ***
${result}
${report_created}
${client}
${factory}
${start_date}
${nature_of_work}
${wage_result}

*** Test Cases ***
Verify that the work bonus is calculated correctly for an employee with a monthly wage of 2218
    [Documentation]    Verify that the work bonus is calculated correctly for an employee with a monthly wage of 2218.
    [Tags]  C_7238  WorkBonus  WhiteCollar
    Given I have an employee with a wage of 2218
    When I finalize the wages for the employee
    Then The work bonus should be calculated correctly for the wage 2218

Verify that the work bonus is calculated correctly for an employee with a wage of 2800
    [Documentation]    Verify that the work bonus is calculated correctly for an employee with a wage of 2800.
    [Tags]  C_7239  WorkBonus  WhiteCollar
    Given I have an employee with a wage of 2800
    When I finalize the wages for the employee
    Then The work bonus should be calculated correctly for the wage 2800

Verify that the work bonus is calculated correctly for an employee with a wage of 3400
    [Documentation]    Verify that the work bonus is calculated correctly for an employee with a wage of 3400.
    [Tags]  C_7240  WorkBonus  WhiteCollar
    Given I have an employee with a wage of 3400
    When I finalize the wages for the employee
    Then The work bonus should be calculated correctly for the wage 3400

Verify that the work bonus is calculated correctly for a Blue Collar employee with a wage of 12.00€ per hour
    [Documentation]    Verify that the work bonus is calculated correctly for a Blue Collar employee with a wage of 12.00€ per hour.
    [Tags]  C_7241  WorkBonus   BlueCollar
    Given I have a blue collar employee with a wage of 12.00 per hour
    When I finalize the wages for the employee
    Then The work bonus should be calculated correctly for the wage 12.00

Verify that the work bonus is calculated correctly for a Blue Collar employee with a wage of 17€ per hour
    [Documentation]    Verify that the work bonus is calculated correctly for a Blue Collar employee with a wage of 17€ per hour.
    [Tags]  C_7242  WorkBonus   BlueCollar
    Given I have a blue collar employee with a wage of 17 per hour
    When I finalize the wages for the employee
    Then The work bonus should be calculated correctly for the wage 17

Verify that the work bonus is calculated correctly for a Blue Collar employee with a wage of 20€ per hour
    [Documentation]    Verify that the work bonus is calculated correctly for a Blue Collar employee with a wage of 20€ per hour.
    [Tags]  C_7243  WorkBonus   BlueCollar
    Given I have a blue collar employee with a wage of 20 per hour
    When I finalize the wages for the employee
    Then The work bonus should be calculated correctly for the wage 20

*** Keywords ***
I have an employee with a wage of ${wage}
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

I have a blue collar employee with a wage of ${wage} per hour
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
    ${events}=  Get Public Event For Reference  client=${client}
    ...    event_name=payslip  reference=${result}[person][ssin]  finalizationId=${wage_result}[periods_processed][0][finalization_id]
    Should Not Be Empty  ${events}  msg=The public event for the payment slip should be generated
    FOR    ${event}    IN    @{events}
        Log Dictionary  ${event}
        IF  """${nature_of_work}""" == "BLUE_COLLAR"
            ${wage}=  Find Object By Key  obj=${event}[subTotals][grossTotal]  target_key=total
        END
        Log List  ${event}[subTotals][socialSecurityContributionsAndDeductions][wageElements]
        ${calculated_work_bonus}=  Calculate Work Bonus And Compare  basic_wage=${wage}
        ...    calculation_date=${start_date}   type_of_employment=${nature_of_work}
        ...    wageElements=${event}[subTotals][socialSecurityContributionsAndDeductions][wageElements]
        Should Be True  ${calculated_work_bonus}  msg=The calculated work bonus does not match the expected value for the wage ${wage}
    END