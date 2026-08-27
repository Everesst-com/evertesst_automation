*** Settings ***
Documentation     Tests for vacation certificate calculations for different employee types.
Library        resources/test_helpers.py
Library        resources/test_helpers_wages.py
Library        resources/utils/json_helpers.py
Library        ExceptionTracebackListener.py   ${report_created}   ERROR
Library        Collections

*** Variables ***
${result}
${report_created}
${ENV}
${client}
${factory}
${wage_results}

*** test cases ***
Verify that a vacation certificate with single and double hours can be created for a white collar employee
    [Documentation]    Verify that a vacation certificate with single and double hours can be created for a white collar employee.
    [Tags]  C_12202   VacationCertificate   WhiteCollar
    Given I have created a company, an employee and a white collar agreement
    When I create a vacation certificate for the employee with a previous WhiteCollar employment that has 3000, 2000 and 250 pay
    And I recalculate the wage
    Then The wage calculation should contain the vacation pay

Verify that a vacation certificate with total gross and gross year wage can be created for a blue collar employee
    [Documentation]    Verify that a vacation certificate with total gross and gross year wage can be created for a blue collar employee.
    [Tags]  C_12203   VacationCertificate   BlueCollar
    Given I have created a company, an employee and a white collar agreement
    When I create a vacation certificate for the employee with a previous BlueCollar employment that has 800 and 900 pay
    And I recalculate the wage
    Then The wage calculation should contain the vacation pay

*** Keywords ***
I have created a company, an employee and a white collar agreement
    ${wage_validation_end_date}=  Get Date  month=1  day=31
    ${c}=    Create Base Setup  client=${client}  prefix=tst
    Set Suite Variable    ${result}   ${c}[1]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Should Not Be Empty  ${result}[person][person_id]
    Should Not Be Empty  ${result}[company][company_id]
    Should Not Be Empty  ${result}[agreement][agreement_id]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty
    Set Suite Variable    ${factory}   ${c}[0]

I create a vacation certificate for the employee with a previous WhiteCollar employment that has ${single}, ${double} and ${supplementary} pay
    ${start_date}=  Get Date  day=1  month=1  year=2025
    ${end_date}=  Get Date  day=31  month=1  year=2025
    ${vacation_ess_ref}=  Random Reference   prefix=vac
    ${whiteCollarInformation}=  Create Dictionary   singleVacationPay=${single}  doubleVacationPay=${double}  supplementaryDoubleVacationPay=${supplementary}   interim=${False}
    ${result}=  Add Vacation Certificate  
    ...  client=${client}  setup=${result}  start_date=${start_date}  end_date=${end_date}  
    ...  employment_fraction_numerator=40  employment_fraction_denominator=40  
    ...  whiteCollarInformation=${whiteCollarInformation}
    ...  vacation_ess_ref=${vacation_ess_ref}

I create a vacation certificate for the employee with a previous BlueCollar employment that has ${total} and ${gross} pay
    ${start_date}=  Get Date  day=1  month=1  year=2025
    ${end_date}=  Get Date  month=1  day=31  year=2025
    ${vacation_ess_ref}=  Random Reference   prefix=vac
    ${blueCollarInformation}=  Create Dictionary   totalGrossVacationPay=${total}  grossYearWage108Percent=${gross}
    ${result}=  Add Vacation Certificate  
    ...  client=${client}  setup=${result}  start_date=${start_date}  end_date=${end_date}  
    ...  employment_fraction_numerator=36  employment_fraction_denominator=40  is_blue_collar=${True}  nonAssimilatedHours=80
    ...  blue_collar_information=${blueCollarInformation}
    ...  vacation_ess_ref=${vacation_ess_ref}

I recalculate the wage
    ${wage_period_end_date}=  Get Date  month=6  day=31
    Log Dictionary  ${result}[wage_validation][results][0]
    ${r}=  Recalculate Wage   factory=${factory}   
    ...    triggered_at=${result}[wage_validation][results][0][creationTime]  wage_period_end_date=${wage_period_end_date}
    Should Not Be Empty  ${r}[0]
    Should Not Be Empty  ${r}[1]
    Log List  ${r}[0]
    Set Test Variable  ${wage_results}  ${r}[0]

The wage calculation should not contain any vacation pay
    FOR  ${result}  IN  @{wage_results}
        Log Dictionary  ${result}
        ${wage_details}=  Get Wage Calculation Details  factory=${factory}  calculation_id=${result}[wageCalculationId]
        Log Dictionary  ${wage_details}
    END

The wage calculation should contain the vacation pay
    FOR  ${result}  IN  @{wage_results}
        Log Dictionary  ${result}
        ${wage_details}=  Get Wage Calculation Details  factory=${factory}  calculation_id=${result}[wageCalculationId]
        Log Dictionary  ${wage_details}
        ${result}=  Find Object By Key Value  obj=${wage_details}  target_key=wageCode  target_value=0334
        Should Not Be Empty  ${result}   msg=The wage calculation does not contain the correct the wage code 0334
    END