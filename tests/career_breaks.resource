*** Settings ***
Library    resources/test_helpers.py
Library    Collections

*** Variables ***
${factory}
${result}


*** Keywords ***
I add the progressive work resumption to the agreement
    ${r}=  Add Progressive Work Resumption   factory=${factory}
    ...    agreement_ess_ref=${result}[agreement][agreement_id]
    ...    person_ess_ref=${result}[person][person_ess_reference]
    Should Not Be Empty   ${r}
    Log Dictionary   ${r}
    Should Not Be Empty  ${r}[working_times]

I add the involuntary part-time work to the agreement
    ${r}=  Add Involuntary Part Times   factory=${factory}
    ...    person_ess_reference=${result}[person][person_ess_reference]
    ...    agreement_ess_ref=${result}[agreement][agreement_id]
    Should Not Be Empty   ${r}
    Log Dictionary   ${r}
    Should Not Be Empty  ${r}[working_times]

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