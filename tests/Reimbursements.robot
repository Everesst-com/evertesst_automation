*** Settings ***
Documentation     Tests for reimbursement calculations for different employee types.
Resource    tests/resources/wages.resource
Library     ExceptionTracebackListener.py   ${report_created}   ERROR
Library     String

*** Variables ***
${client}
${report_created}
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
    When I wait for the wage calculation  use_detail=${True}
    Then The calculation results should contain value  510

Verify that the reimbursement for a Managing Director with code 520 is happening
    [Documentation]    Verify that the calculation for a managing director with reimbursement code 520 is happening.
    [Tags]  C_5843   Reimbursement   ManagingDirector
    Given I have created a company, an employee and a managing director agreement
    And I add the reimbursement with code 520 and amount 15
    When I wait for the wage calculation   use_detail=${True}
    Then The calculation results should contain value  520

Verify that the reimbursement calculation for a student employee with code 516 is happening
    [Documentation]    Verify that the calculation for a student employee with reimbursement code 516 is happening.
    [Tags]  C_5844   Reimbursement   Student
    Given I have created a company, an employee with a student agreement
    And I add the reimbursement with code 516 and amount 20
    When I wait for the wage calculation   use_detail=${True}
    Then The calculation results should contain value  516

Verify that the reimbursement calculation for a flexi employee with code 516 is happening
    [Documentation]    Verify that the calculation for a flexi employee with reimbursement code 516 is happening.
    [Tags]  C_13254  Reimbursement   Flexi
    Given I create a company, an employee and a flexi contract for that employee
    And I add the reimbursement with code 516 and amount 20
    When I wait for the wage calculation   use_detail=${True}
    Then The calculation results should contain value  516

Verify that the reimbursement calculation for a IBO employee with code 520 is happening
    [Documentation]    Verify that the calculation for an employee having an IBO agreement with reimbursement code 516 is happening.
    [Tags]  C_13255  Reimbursement   IBO
    Given I have created a company, an employee with an IBO agreement
    And I add the reimbursement with code 516 and amount 20
    When I wait for the wage calculation   use_detail=${True}
    Then The calculation results should contain value  516

*** Keywords ***
I have created a company, an employee
    ${end_date}=  Get Date  day=31  month=1
    ${c}=    Create Base Setup  client=${client}  prefix=tst
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable    ${result}   ${c}[1]
    Should Not Be Empty   ${result}[wage_validation][results][0]  msg=The wage validation results should not be empty
    Log Dictionary  ${result}
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[wage_validation][results][0]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Set Suite Variable    ${company}   ${result}[company]
    Set Suite Variable    ${agreement}   ${result}[agreement]
    Set Suite Variable    ${wage_result}   ${result}[wage_validation][results][0]
    Set Test Variable  ${wage_period_end_date}  ${end_date}
    
I have created a company, an employee and a managing director agreement
    ${end_date}=  Get Date  day=31  month=1
    ${c}=    Create Base Setup  client=${client}  prefix=mdtst   agreement_type=managing_director
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Should Not Be Empty   ${result}[wage_validation][results][0]  msg=The wage validation results should not be empty
    Log Dictionary  ${result}
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Set Suite Variable    ${company}   ${result}[company]
    Set Suite Variable    ${agreement}   ${result}[agreement]
    Set Suite Variable    ${wage_result}   ${result}[wage_validation][results][0]
    Set Test Variable  ${wage_period_end_date}  ${end_date}

I have created a company, an employee with a student agreement
    ${start_date}  Get Date  month=7  day=1
    ${end_date}    Get Date  month=7  day=31
    ${company_start_date}=    Get Date  month=1  day=1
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
    Set Test Variable  ${wage_period_end_date}  ${end_date}

I have created a company, an employee with an IBO agreement
    ${start_date}  Get Date  month=1  day=1
    ${end_date}    Get Date  month=3  day=31
    ${c}=   Create Base Setup
    ...    client=${client}
    ...    prefix=flxtst  
    ...    start_date=${start_date}
    ...    end_date=${end_date}
    ...    wage_validation_end_date=${end_date}
    ...    company_end_date=${EMPTY}
    ...    agreement_type=IBO
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Set Test Variable    ${start_date}   ${c}[2]
    Log Dictionary  ${result}[wage_validation]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Set Test Variable  ${wage_period_end_date}  ${end_date}

I create a company, an employee and a flexi contract for that employee
    ${start_date}=  Get Date  month=4   day=1
    ${end_date}=  Get Date  month=4  day=30
    ${c}=  Create Base Setup  client=${client}  prefix=fltst  start_date=${start_date}
    ...    end_date=${end_date}  wage_validation_end_date=${end_date}
    ...    company_end_date=${EMPTY}  is_flexi=True
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Set Test Variable    ${start_date}   ${c}[2]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[person][person_id]
    Should Not Be Empty  ${result}[company][company_id]
    Should Not Be Empty  ${result}[agreement][agreement_id]
    Set Test Variable  ${wage_period_end_date}  ${end_date}
    Set Test Variable  ${start_date}  ${start_date}

I add the reimbursement with code ${code} and amount ${amount}
    ${start_date}  Get Date  month=1  day=1
    ${reimbursement_result}=    Create Reimbursement for agreement
    ...    client=${client}
    ...    setup=${result}
    ...    reimbursement_code=${code}    amount=${amount}  start_date=${start_date}   end_date=${None}
    Should Not Be Empty   ${reimbursement_result}  msg=Failed to create reimbursement with code ${code} for the agreement

The calculation results should contain value
    [Arguments]    ${code}
    Log List  ${wage_results}
    ${length}=  Get Length  ${wage_results}
    Should Be True  ${length} > 0    msg=The wage calculation results are empty.
    Should Not Be Empty   ${wage_results}[0][remainingNet][wageElements]
    Log List  ${wage_results}[0][remainingNet][wageElements]
    
    ${length}=    Get Length   ${code}
    IF   ${length} == 3
        ${code}=    Set Variable    0${code}
    END
    
    ${check}=  Is Wage Code Present   wage_results=${wage_results}[0][remainingNet][wageElements]    wage_code=${code}
    Should Be True   ${check}    Wage code ${code} not found in wage elements.