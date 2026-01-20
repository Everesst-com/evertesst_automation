*** Settings ***
Documentation     Tests for reimbursement calculations for different employee types.
Library    resources/utils/date_helpers.py
Library    resources/test_helpers.py
Library    Collections

*** Variables ***
${client}
${result}
${company}
${agreement}
${reimbursement_result}
${wage_result}

*** test cases ***

Verify that the reimbursement calculation for code 510 is happening
    [Documentation]    Verify that the calculation for reimbursement code 510 is happening.
    [Tags]    Reimbursements   WhiteCollar
    Given I have created a company, an employee
    And I add the reimbursement with code 510 and amount 10
    When The wage calculation is done
    #Then The calculation results should contain values

Verify that the reimbursement for a Managing Director with code 520 is happening
    [Documentation]    Verify that the calculation for a managing director with reimbursement code 520 is happening.
    [Tags]    Reimbursements   ManagingDirector
    Given I have created a company, an employee and a managing director agreement
    And I add the reimbursement for managing director with code 520 and amount 15
    When The wage calculation is done
    #Then The calculation results should contain values


*** Keywords ***
I have created a company, an employee
    ${c}=    Create Base Setup  client=${client}  prefix=tst
    Set Suite Variable    ${result}   ${c}[1]
    Log Dictionary  ${result}
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[wage_validation][results][0]
    Set Suite Variable    ${company}   ${result}[company]
    Set Suite Variable    ${agreement}   ${result}[agreement]
    Set Suite Variable    ${wage_result}   ${result}[wage_validation][results][0]
    
I have created a company, an employee and a managing director agreement
    ${c}=    Create Base Setup  client=${client}  prefix=mdtst   agreement_type=managing_director
    Set Suite Variable    ${result}   ${c}[1]
    Log Dictionary  ${result}
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Set Suite Variable    ${company}   ${result}[company]
    Set Suite Variable    ${agreement}   ${result}[agreement]
    Set Suite Variable    ${wage_result}   ${result}[wage_validation][wage_validation][results][0]

I add the reimbursement with code ${code} and amount ${amount}
    ${start_date}  date_helpers.Get Date  month=7  day=1
    ${reimbursement_result}=    Create Structural Agreement Reimbursement   client=${client}  structural_employee_agreement=${agreement}[agreement_ess_reference]  reimbursement_code=${code}    amount=${amount}  start_date=${start_date}   end_date=${None}
    Should Not Be Empty   ${reimbursement_result}

I add the reimbursement for managing director with code ${code} and amount ${amount}
    ${start_date}  date_helpers.Get Date  month=7  day=1
    ${reimbursement_result}=    Create Managing Director Reimbursement    client=${client}  managing_director_employee_agreement=${agreement}[agreement_ess_reference]  reimbursement_code=${code}    amount=${amount}  start_date=${start_date}   end_date=${None}
    Should Not Be Empty   ${reimbursement_result}

The wage calculation is done
    ${wage_result}=    Trigger Wage Calculation   client=${client}   wage_calculation_id=${wage_result}[wageCalculationId]
    Should Not Be Empty   ${wage_result}

The calculation results should contain values
    Should Not Be Empty  ${wage_result}[companyContributionsForPerson]
    Should Not Be Empty  ${wage_result}[companySocialSecurityContributionsAndDeductionsForGovernment]
    Should Not Be Empty  ${wage_result}[grossTotal]
    Should Not Be Empty  ${wage_result}[netCalculatedAmount]
    Should Not Be Empty  ${wage_result}[taxableAmount]