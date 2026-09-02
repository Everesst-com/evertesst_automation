*** Settings ***
Documentation     This test suite is for testing the onboarding process with a person
Resource   tests/resources/pulsar.resource

Test Setup  Pulsar cleanup
Test Teardown  Close Pulsar Client  ${pulsar_client}

Library    resources/test_helpers.py
library    resources/test_helpers_wages.py
Library    ExceptionTracebackListener.py   ${report_created}   ERROR
Library    Collections

*** Variables ***
${result}
${report_created} 
${client}
${wage_result}
${factory}
${wage_validation_end_date}
${start_date}

*** Test Cases ***
Verify that the Onboarding process with a Person is working correctly and is generating the correct events
    [Documentation]    This test case verifies the onboarding process with a person
    [Tags]    onboarding    C_12232   Regression
    Given I have created a company, an employee and an agreement using the person onboarding
    And The pulsar CompanyOnboardingApprovedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar ContractValidatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar CompanyOnboardingCompletedWithoutTodosPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar PersonValidatedPublicEvent events should contain data for the person with reference ${result}[person][person_ess_reference]
    And The pulsar StructuralEmployeeAgreementValidatedPublicEvent events should contain data for the person with reference ${result}[person][person_ess_reference]
    When The calculation is done
    And The pulsar WageCalculationCalculatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]  timeout_seconds=10  break_on_first_occurrence=${True}
    And The pulsar BasicWagesValidatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar ImposedGrossWageElementsValidatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    Then I finalize the wages for the employee
    And The pulsar PayslipCreatedPublicEvent events should contain data for the person with reference ${result}[person][person_ess_reference]
    And The pulsar VacationBalanceCalculatedForEmployeePublicEvent events should contain data for the person with reference ${result}[person][person_ess_reference]
    And The pulsar WageCalculationFinalizedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]

Verify that onboarding with a person also works for a person with a flexi contract
    [Documentation]    This test case verifies the onboarding process with a person for a flexi contract
    [Tags]  onboarding  flexi  C_12234  Regression
    Given I have created a company, an employee and an agreement using the person onboarding with a flexi contract
    And The pulsar CompanyOnboardingApprovedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar ContractValidatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar CompanyOnboardingCompletedWithoutTodosPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar PersonValidatedPublicEvent events should contain data for the person with reference ${result}[person][person_ess_reference]
    And The pulsar OccasionalEmployeeAgreementValidatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    When The calculation is done
    And The pulsar WageCalculationCalculatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]  timeout_seconds=10  break_on_first_occurrence=${True}
    And The pulsar BasicWagesValidatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    Then I finalize the wages for the employee
    And The pulsar PayslipCreatedPublicEvent events should contain data for the person with reference ${result}[person][person_ess_reference]
    And The pulsar VacationBalanceCalculatedForEmployeePublicEvent events should contain data for the person with reference ${result}[person][person_ess_reference]
    And The pulsar WageCalculationFinalizedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]

*** Keywords ***
I have created a company, an employee and an agreement using the person onboarding
    ${start_date}=  Get Date  day=1  month=1
    ${wage_validation_end_date}=  Get Date  day=1  month=31
    ${c}=  Create Base Setup Onbarding  client=${client}  
    ...    prefix=otst  start_date=${start_date}
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Set Test Variable    ${start_date}   ${c}[2]
    Set Test Variable    ${wage_validation_end_date}   ${wage_validation_end_date}
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[person][person_id]
    Should Not Be Empty  ${result}[company][company_id]
    Should Not Be Empty  ${result}[agreement][agreement_id]
    Should Not Be Empty  ${result}[wage_validation][results]  msg=The wage validation results should not be empty

I have created a company, an employee and an agreement using the person onboarding with a flexi contract
    ${start_date}=  Get Date  month=4   day=1
    ${end_date}=  Get Date  month=4  day=30
    ${wage_validation_end_date}=  Get Date  month=4  day=30
    ${c}=  Create Base Setup Onbarding  client=${client}  
    ...    prefix=fotst
    ...    start_date=${start_date}
    ...    end_date=${end_date}
    ...    is_flexi=${True}
    ...    wage_validation_end_date=${end_date}
    ...    company_end_date=${EMPTY}
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Set Test Variable    ${start_date}   ${c}[2]
    Set Test Variable    ${wage_validation_end_date}   ${wage_validation_end_date}
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[person][person_id]
    Should Not Be Empty  ${result}[company][company_id]
    Should Not Be Empty  ${result}[agreement][agreement_id]
    Should Not Be Empty  ${result}[wage_validation][results]  msg=The wage validation results should not be empty

The calculation is done
    Should Not Be Empty   ${result}[wage_validation]
    ${result}=  Check Wage Calculation Is Valid  ${result}[wage_validation][details][0]
    Should Be True  ${result}  msg=The wage calculation should be valid

I finalize the wages for the employee
    ${r}=  Complete Wage Calculation   factory=${factory}  setup=${result}  end_date=${wage_validation_end_date}  start_date=${start_date}
    Should Not Be Empty  ${r}
    Set Test Variable  ${wage_result}  ${r}