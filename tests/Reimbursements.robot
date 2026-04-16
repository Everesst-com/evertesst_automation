*** Settings ***
Documentation     Tests for reimbursement calculations for different employee types.
Library    resources/utils/date_helpers.py
Library    resources/test_helpers.py
Library    resources/test_helpers_wages.py
Library    Collections
Library    String

*** Variables ***
${client}
${result}
${company}
${agreement}
${factory}
${reimbursement_result}
${wage_result}
${event_result}

*** test cases ***

Verify that the reimbursement calculation for code 510 is happening
    [Documentation]    Verify that the calculation for reimbursement code 510 is happening.
    [Tags]   C_5842  Reimbursement   WhiteCollar
    Given I have created a company, an employee
    And I add the reimbursement with code 510 and amount 10
    When The wage calculation is done
    Then The calculation results should contain value  510

Verify that the reimbursement for a Managing Director with code 520 is happening
    [Documentation]    Verify that the calculation for a managing director with reimbursement code 520 is happening.
    [Tags]  C_5843   Reimbursement   ManagingDirector
    Given I have created a company, an employee and a managing director agreement
    And I add the reimbursement for managing director with code 520 and amount 15
    When The wage calculation is done
    Then The calculation results should contain value  520

Verify that the reimbursement calculation for a student employee with code 516 is happening
    [Documentation]    Verify that the calculation for a student employee with reimbursement code 516 is happening.
    [Tags]  C_5844   Reimbursement   Student
    Given I have created a company, an employee with a student agreement
    And I add the reimbursement for the student with code 516 and amount 20
    When The wage calculation is done
    Then The calculation results should contain value  516


*** Keywords ***
I have created a company, an employee
    ${c}=    Create Base Setup  client=${client}  prefix=tst
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable    ${result}   ${c}[1]
    Should Not Be Empty   ${result}[wage_validation][results][0]  msg=The wage validation results should not be empty
    Log Dictionary  ${result}
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[wage_validation][results][0]
    Set Suite Variable    ${company}   ${result}[company]
    Set Suite Variable    ${agreement}   ${result}[agreement]
    Set Suite Variable    ${wage_result}   ${result}[wage_validation][results][0]
    
I have created a company, an employee and a managing director agreement
    ${c}=    Create Base Setup  client=${client}  prefix=mdtst   agreement_type=managing_director
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Should Not Be Empty   ${result}[wage_validation][results][0]  msg=The wage validation results should not be empty
    Log Dictionary  ${result}
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Set Suite Variable    ${company}   ${result}[company]
    Set Suite Variable    ${agreement}   ${result}[agreement]
    Set Suite Variable    ${wage_result}   ${result}[wage_validation][results][0]

I have created a company, an employee with a student agreement
    ${start_date}  date_helpers.Get Date  month=7  day=1
    ${end_date}    date_helpers.Get Date  month=7  day=31
    ${company_start_date}=    date_helpers.Get Date  month=1  day=1
    ${c}=   Create Base Setup  client=${client}  prefix=wstst
    ...    start_date=${start_date}  end_date=${end_date}
    ...    wage_validation_end_date=${end_date}    company_start_date=${company_start_date}
    ...    company_end_date=${EMPTY}   is_student=True
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Should Not Be Empty   ${result}[wage_validation][results][0]  msg=The wage validation results should not be empty
    Log Dictionary  ${result}
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Set Suite Variable    ${company}   ${result}[company]
    Set Suite Variable    ${agreement}   ${result}[agreement]
    Set Suite Variable    ${wage_result}   ${result}[wage_validation][results][0]

I add the reimbursement with code ${code} and amount ${amount}
    ${start_date}  date_helpers.Get Date  month=1  day=1
    ${reimbursement_result}=    Create Structural Agreement Reimbursement   client=${client}
    ...    structural_employee_agreement=${agreement}[agreement_ess_reference]
    ...    reimbursement_code=${code}    amount=${amount}  start_date=${start_date}   end_date=${None}
    Should Not Be Empty   ${reimbursement_result}  msg=Failed to create reimbursement with code ${code} for the agreement

I add the reimbursement for managing director with code ${code} and amount ${amount}
    ${start_date}  date_helpers.Get Date  month=1  day=1
    ${reimbursement_result}=    Create Managing Director Reimbursement   client=${client}
    ...    employee_agreement=${agreement}[agreement_ess_reference]
    ...    reimbursement_code=${code}    amount=${amount}  start_date=${start_date}   end_date=${None}
    Should Not Be Empty   ${reimbursement_result}  msg=Failed to create reimbursement with code ${code} for the managing director agreement

I add the reimbursement for the student with code ${code} and amount ${amount}
    ${start_date}  date_helpers.Get Date  month=1  day=1
    ${reimbursement_result}=    Create Student Reimbursement   client=${client}
    ...    employee_agreement=${agreement}[agreement_ess_reference]   reimbursement_code=${code}
    ...    amount=${amount}  start_date=${start_date}   end_date=${None}
    Should Not Be Empty   ${reimbursement_result}  msg=Failed to create reimbursement with code ${code} for the student agreement

The wage calculation is done
    Should Not Be Empty   ${result}[wage_validation]
    Log Dictionary   ${result}[wage_validation][results][0]
    ${wage_period_end_date}=    test_helpers.Get Date   month=1   day=31
    ${r}=   Wait For Wage Calculation   factory=${factory}   setup=${result}   wage_period_end_date=${wage_period_end_date}
    Set Suite Variable   ${event_result}   ${r}
    Log List   ${event_result}
    Log Dictionary   ${event_result}[1]

The calculation results should contain value
    [Arguments]    ${code} 
    Should Not Be Empty   ${event_result}[1][details][0][remainingNet][wageElements]
    Log List  ${event_result}[1][details][0][remainingNet][wageElements]
    
    ${length}=    Get Length   ${code}
    IF   ${length} == 3
        ${code}=    Set Variable    0${code}
    END
    
    ${check}=  Is Wage Code Present   wage_results=${event_result}[1][details][0][remainingNet][wageElements]    wage_code=${code}
    Should Be True   ${check}    Wage code ${code} not found in wage elements.