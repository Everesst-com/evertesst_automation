*** Settings ***
Library    resources/test_helpers.py
Library    resources/test_helpers_wages.py
Library    utils/json_helpers.py
Library    Collections

*** Variables ***
${factory}
${result}
${wage_results}
${start_date}
${end_date}
${excluded_days}

*** Keywords ***
I add the part-time parental leave to the agreement
    ${start_date}=  Get Date  month=3  day=1
    ${end_date}=  Get Date  month=3  day=31
    ${r}=  Add Career Break   factory=${factory}   agreement_id=${result}[agreement][agreement_id]   start_date=${start_date}   end_date=${end_date}
    Should Not Be Empty   ${r}
    Log Dictionary   ${r}
    Should Not Be Empty  ${r}[working_times]
    ${excluded_days}=  Create List  Wed
    Set Test Variable  ${start_date}  ${start_date}
    Set Test Variable  ${end_date}  ${end_date}
    Set Test Variable  ${excluded_days}  ${excluded_days}

I add the progressive work resumption to the agreement
    ${r}=  Add Progressive Work Resumption   factory=${factory}
    ...    agreement_id=${result}[agreement][agreement_id]
    ...    person_ess_ref=${result}[person][person_ess_reference]
    Should Not Be Empty   ${r}
    Log Dictionary   ${r}
    Should Not Be Empty  ${r}[working_times]
    ${start_date}=  Get Date  month=3  day=1
    ${end_date}=  Get Date  month=3  day=31
    Set Test Variable  ${start_date}  ${start_date}
    Set Test Variable  ${end_date}  ${end_date}
    ${excluded_days}=  Create List  Tue  Thu
    Set Test Variable  ${excluded_days}  ${excluded_days}

I add the involuntary part-time work to the agreement
    ${r}=  Add Involuntary Part Times   factory=${factory}
    ...    person_ess_reference=${result}[person][person_ess_reference]
    ...    agreement_id=${result}[agreement][agreement_id]
    Should Not Be Empty   ${r}
    Log Dictionary   ${r}
    Should Not Be Empty  ${r}[working_times]
    ${start_date}=  Get Date  month=7  day=1
    ${end_date}=  Get Date  month=7  day=31
    Set Test Variable  ${start_date}  ${start_date}
    Set Test Variable  ${end_date}  ${end_date}
    ${excluded_days}=  Create List  Wed
    Set Test Variable  ${excluded_days}  ${excluded_days}

I add the part-time credit leave to the agreement
    ${start_day}=  Get Date  day=1  month=3
    ${end_day}=  Get Date  day=31  month=5
    ${career_break}=  Create Dictionary  type  PART_TIME_TIME_CREDIT  hours  8
    ${day1}=  Create Day  day_number=1  employmentHour=8
    ${day2}=  Create Day  day_number=2  employmentHour=8
    ${day3}=  Create Day  day_number=3  employmentHour=8  careerBreaks=${career_break}
    ${day4}=  Create Day  day_number=4  employmentHour=8
    ${day5}=  Create Day  day_number=5  employmentHour=8
    ${day6}=  Create Day  day_number=6
    ${day7}=  Create Day  day_number=7
    ${days}=  Create List  ${day1}  ${day2}  ${day3}  ${day4}  ${day5}  ${day6}  ${day7}
    ${working_time_1}=  Create Working Time  start_date=${start_day}  end_date=${end_day}   days=${days}  denominator=40.0
    ${start_day}=  Get Date  day=1  month=6
    ${day1}=  Create Day  day_number=1  employmentHour=8
    ${day2}=  Create Day  day_number=2  employmentHour=8
    ${day3}=  Create Day  day_number=3  employmentHour=8
    ${day4}=  Create Day  day_number=4  employmentHour=8
    ${day5}=  Create Day  day_number=5  employmentHour=8
    ${day6}=  Create Day  day_number=6
    ${day7}=  Create Day  day_number=7
    ${days}=  Create List  ${day1}  ${day2}  ${day3}  ${day4}  ${day5}  ${day6}  ${day7}
    ${working_time_2}=  Create Working Time  start_date=${start_day}  end_date=${None}   days=${days}  denominator=40.0
    ${schedule}=  Create List  ${working_time_1}  ${working_time_2}
    ${r}=   Add Working Times With Schedule  factory=${factory}
    ...    agreement_id=${result}[agreement][agreement_id]  working_schedule=${schedule}
    Log Dictionary  ${r}
    Should Not Be Empty  ${r}[working_times]
    ${start_day}=  Get Date  day=1  month=3
    ${end_day}=  Get Date  day=31  month=3
    Set Test Variable  ${start_date}  ${start_day}
    Set Test Variable  ${end_date}  ${end_day}
    ${excluded_days}=  Create List  Wed
    Set Test Variable  ${excluded_days}  ${excluded_days}

I add the Full-time credit leave to the agreement
    ${start_day}=  Get Date  day=1  month=3
    ${end_day}=  Get Date  day=31  month=5
    ${career_break}=  Create Dictionary  type  FULL_TIME_TIME_CREDIT  hours  8
    ${day1}=  Create Day  day_number=1  employmentHour=8  careerBreaks=${career_break}
    ${day2}=  Create Day  day_number=2  employmentHour=8  careerBreaks=${career_break}
    ${day3}=  Create Day  day_number=3  employmentHour=8  careerBreaks=${career_break}
    ${day4}=  Create Day  day_number=4  employmentHour=8  careerBreaks=${career_break}
    ${day5}=  Create Day  day_number=5  employmentHour=8  careerBreaks=${career_break}
    ${day6}=  Create Day  day_number=6
    ${day7}=  Create Day  day_number=7
    ${days}=  Create List  ${day1}  ${day2}  ${day3}  ${day4}  ${day5}  ${day6}  ${day7}
    ${working_time_1}=  Create Working Time  start_date=${start_day}  end_date=${end_day}   days=${days}  denominator=40.0
    ${start_day}=  Get Date  day=1  month=6
    ${day1}=  Create Day  day_number=1  employmentHour=8
    ${day2}=  Create Day  day_number=2  employmentHour=8
    ${day3}=  Create Day  day_number=3  employmentHour=8
    ${day4}=  Create Day  day_number=4  employmentHour=8
    ${day5}=  Create Day  day_number=5  employmentHour=8
    ${day6}=  Create Day  day_number=6
    ${day7}=  Create Day  day_number=7
    ${days}=  Create List  ${day1}  ${day2}  ${day3}  ${day4}  ${day5}  ${day6}  ${day7}
    ${working_time_2}=  Create Working Time  start_date=${start_day}  end_date=${None}   days=${days}  denominator=40.0
    ${schedule}=  Create List  ${working_time_1}  ${working_time_2}
    ${r}=   Add Working Times With Schedule  factory=${factory}
    ...    agreement_id=${result}[agreement][agreement_id]  working_schedule=${schedule}
    Log Dictionary  ${r}
    Should Not Be Empty  ${r}[working_times]

I add PWR in the previous month to the agreement
    ${start_ill_date}=  Get Date  months=-1  day=5
    ${end_ill_date}=  Get Date  months=-1  day=5
    ${start_pwr_date}=  Get Date  months=-1  day=5
    ${end_pwr_date}=  Get Date  months=-1  day=21
    ${r}=  Add Progressive Work Resumption
    ...    factory=${factory}
    ...    agreement_id=${result}[agreement][agreement_id]
    ...    person_ess_ref=${result}[person][person_ess_reference]
    ...    start_ill_date=${start_ill_date}
    ...    end_ill_date=${end_ill_date}
    ...    start_pwr_date=${start_pwr_date}
    ...    end_pwr_date=${end_pwr_date}
    Should Not Be Empty   ${r}
    Log Dictionary   ${r}
    Should Not Be Empty  ${r}[working_times]

The wage calculation should have an ${excluded_performance_code} entry
    [Arguments]  ${start_date}    ${end_date}

    ${work_info}=   Get Workdays In Period  start_date=${start_date}  end_date=${end_date}
    Log Dictionary  ${work_info}
    FOR  ${result}  IN  @{wage_results}
        Log Dictionary  ${result}
        ${wage_details}=  Get Wage Calculation Details  factory=${factory}  calculation_id=${result}[wageCalculationId]
        Log Dictionary  ${wage_details}
        ${wage_element}=  Find Object By Key Value   obj=${wage_details}  target_key=wageCode   target_value=0100
        Log Dictionary  ${wage_element}
        ${length}=  Get Length  ${wage_element}
        Should Be True  ${length} > 0   msg=No wage element with code 0100 found in the wage calculation results
        ${wage_element_details}=  Get Wage Element Details   factory=${factory}  calculation_id=${result}[wageCalculationId]   
        ...    element_id=${wage_element}[wageResultElementId]
        Log Dictionary  ${wage_element_details}
        ${employment_fraction}=  Find Object By Key Value  obj=${wage_element_details}   target_key=identifier  target_value=worktimeFraction
        Log Dictionary  ${employment_fraction}
        Should Contain  ${employment_fraction}[value]  ${work_info}[worked_hours]/${work_info}[work_hours]
        IF  ${excluded_performance_code} != None
            ${excluded_performances}=  Find Object By Key Value  obj=${wage_element_details}   target_key=identifier  target_value=${excluded_performance_code}
            Log Dictionary  ${excluded_performances}
            Should Contain  ${excluded_performances}[value]    40/${work_info}[work_hours]
        END
    END

The wage calculation should have a change in working hours
    [Arguments]  ${start_date}    ${end_date}  ${excluded_days}  ${expected_fraction}  ${hours_per_day}=8

    ${work_info}=   Get Weekdays In Period  start_date=${start_date}  end_date=${end_date}  excluded_days=${excluded_days}  hours_per_day=${hours_per_day}
    Log Dictionary  ${work_info}
    FOR  ${result}  IN  @{wage_results}
        Log Dictionary  ${result}
        ${wage_details}=  Get Wage Calculation Details  factory=${factory}  calculation_id=${result}[wageCalculationId]
        ${is_invalid}=  Find Object By Key Value  obj=${wage_details}  target_key=invalid  target_value=True
        Should Be Empty  ${is_invalid}   msg=The wage calculation is invalid
        ${wage_element}=  Find Object By Key Value   obj=${wage_details}  target_key=wageCode   target_value=0100
        Log Dictionary  ${wage_element}
        ${wage_element_details}=  Get Wage Element Details   factory=${factory}  calculation_id=${result}[wageCalculationId]   element_id=${wage_element}[wageResultElementId]
        Log Dictionary  ${wage_element_details}
        ${employmentFraction}=  Find Object By Key Value  obj=${wage_element_details}  target_key=identifier  target_value=employmentFraction
        Log Dictionary  ${employmentFraction}
        Should Contain  ${employmentFraction}[value]  ${expected_fraction}  msg=The employment fraction should be ${expected_fraction}
        ${worktimeFraction}=  Find Object By Key Value  obj=${wage_element_details}  target_key=identifier  target_value=worktimeFraction
        Log Dictionary  ${worktimeFraction}
        Should Contain  ${worktimeFraction}[value]  ${work_info}[work_hours]/${work_info}[work_hours]   
        ...    msg=The worktime fraction should be ${work_info}[work_hours]/${work_info}[work_hours]
    END