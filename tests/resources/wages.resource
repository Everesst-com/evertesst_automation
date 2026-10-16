*** Settings ***
Library    resources/test_helpers.py
Library    resources/test_helpers_wages.py
Library    Collections
Library    utils/json_helpers.py

Library        ExceptionTracebackListener.py   ${report_created}   ERROR

*** Variables ***
${factory}
${report_created}
${result}
${wage_results}
${wage_period_end_date}
${start_date}
${wage_result}
${event_result}
${wageCalculationId}
${finalization_result}
${events}
*** Keywords ***
I recalculate the wage
    Log Dictionary  ${result}[wage_validation][results][0]
    ${r}=  Recalculate Wage   factory=${factory}   
    ...    triggered_at=${result}[wage_validation][results][0][creationTime]  wage_period_end_date=${wage_period_end_date}
    Should Not Be Empty  ${r}[0]
    Should Not Be Empty  ${r}[1]
    Log List  ${r}[0]
    Set Test Variable  ${wage_results}  ${r}[0]
    Set Test Variable  ${wageCalculationId}  ${r}[0][0][wageCalculationId]
    Capture Created Data    wage_results   ${r}[0]

I cancel the wage calculation
    ${wage_period_end_date}=  Get Date   month=1   day=31
    ${r}=  Complete Wage Calculation   factory=${factory}  setup=${result}
    ...    start_date=${start_date}   end_date=${wage_period_end_date}   cancel=True
    Log Dictionary   ${r}
    Set Test Variable  ${finalization_result}  ${r}

The calculation is done
    Should Not Be Empty   ${result}[wage_validation]
    ${result}=  Check Wage Calculation Is Valid  ${result}[wage_validation][details][0]
    Should Be True  ${result}  msg=The wage calculation should be valid

I wait for the wage calculation
    [Arguments]  ${use_detail}=${False}
    ${r}=  Wait For Wage Calculation   factory=${factory}   setup=${result}   wage_period_end_date=${wage_period_end_date}
    Log Dictionary   ${r}[1]
    Log List   ${r}[0]
    Should Not Be Empty   ${r}[0]   msg=The wage calculation results should not be empty.
    Should Be True  ${r}[1][total_calculations] > 0   msg="The wage calculation results are empty."
    Should Not Be Empty   ${r}[1][details][0]   msg=The wage calculation details should not be empty.
    Set Test Variable  ${wage_results}  ${r}[0]
    Set Test Variable  ${wage_calculation_id}  ${r}[0][0][wageCalculationId]
    Capture Created Data    wage_results   ${r}[0]
    IF  ${use_detail}
        Set Test Variable  ${wage_results}  ${r}[1][details]
    END

I finalize the wages for the employee
    ${r}=  Finalize Employee Wages   factory=${factory}   wage_period_end_date=${wage_period_end_date}   start_date=${start_date}
    Should Not Be Empty  ${r}   msg='Wage finalization failed'
    Log Dictionary  ${r}
    Log List  ${r}[periods_processed]
    Set Suite Variable  ${wage_result}  ${r}
    Should Not Be Empty  ${r}[periods_processed]  msg="No callculation found"
    Capture Created Data    wage_results   ${r}

I complete the wages calculation for the employee
    ${r}=  Complete Wage Calculation   factory=${factory}  setup=${result}   end_date=${wage_period_end_date}   start_date=${start_date}
    Should Not Be Empty   ${r}   msg='Wage finalization failed'
    Log Dictionary   ${r}
    Set Suite Variable   ${event_result}   ${r}
    Should Not Be Empty  ${event_result}[periods_processed]  msg="No callculation found"
    ${r1}=  Get Wage Calculation Details   factory=${factory}   calculation_id=${event_result}[periods_processed][0][wageCalculationId]
    Log Dictionary  ${r1}
    Set Suite Variable  ${wage_result}  ${r1}
    Capture Created Data    wage_results   ${r1}

I finalize the wage calculation again
    ${r}=  Complete Wage Calculation   factory=${factory}
    ...    setup=${result}  end_date=${wage_period_end_date}   start_date=${start_date}  finalization_type=CORRECTIONS_ONLY
    Should Not Be Empty   ${r}   msg='Wage finalization failed'
    Log Dictionary   ${r}
    Set Suite Variable   ${event_result}   ${r}
    ${r1}=  Get Wage Calculation Details  factory=${factory}   calculation_id=${event_result}[periods_processed][0][wageCalculationId]
    Log Dictionary  ${r1}
    Set Suite Variable  ${wage_result}  ${r1}
    Capture Created Data    new_wage_results   ${r1}

The wage calculation is done
    Should Not Be Empty   ${result}[wage_validation]
    Log Dictionary   ${result}[wage_validation][results][0]
    ${r}=   Wait For Wage Calculation   factory=${factory}   setup=${result}   wage_period_end_date=${wage_period_end_date}
    Set Suite Variable   ${event_result}   ${r}
    Log List   ${event_result}
    Log Dictionary   ${event_result}[1]

I filter the WageCalculationCalculated events for the last wage calculation on date ${wage_period_end_date}
    ${filtered_events}=  Filter Last Wage Calculation  events=${events}   wage_period_end_date=${wage_period_end_date}
    Log List  ${filtered_events}
    Set Suite Variable  ${event_result}  ${filtered_events}