*** Settings ***
Documentation     Tests for wage calculation for different employee types and the result in the social security event
Test Setup  Pulsar cleanup
Test Teardown  Close Pulsar Client  ${pulsar_client}

Library    resources/test_helpers.py
Library    resources/test_helpers_events.py
Library    resources/test_helpers_wages.py
Library    resources/test_helper_pulsar.py
Library    libraries/social_security.py
Library    resources/api/pulsar/pulsar_cleanup.py
Library    ExceptionTracebackListener.py   ${report_created}   ERROR
Library    Collections

*** Variables ***
${result}
${report_created}
${ENV}
${client}
${pulsar_client}
${factory}
${start_date}
${end_date}
${wage_result}
${event_result}
${dmfa_result}
${worker_record}
${agreement_type}
${wage_period_end_date}

*** test cases ***
Verify that after the wage calculation is finalized, the social security event contains the correct data
    [Documentation]    Verify that the after the wage calculation is finalized, the social security event
    [Tags]   C_5798   EmployerSocialSecurityPublicEvent   Finalization   WhiteCollar  Regression  Pulsar
    Given I have created a company, an employee and a agreement
    When I finalize the wage calculation
    Then The wage calculation event should contain finalization data
    And The social security event SocialSecurityCalculationsAddedToDmfaDeclarationsPublicEvent should contain data for the company
    And The calculation added event should contain the correct data
    And The social security event EmployerSocialSecurityCalculationFinalizedPublicEvent should contain data for the company
    And The finalized event should contain the correct data

Verify that after the wage calculation is finalized, the social security event contains the correct data for an employee with a company car
    [Documentation]    Verify that the after the wage calculation is finalized, the social security event contains the correct data for an employee with a company car
    [Tags]    C_5799   EmployerSocialSecurityPublicEvent   Finalization   WhiteCollar  CompanyCar  Regression  Pulsar
    Given I have created a company, an employee and an agreement with a company car
    When I finalize the wage calculation
    Then The wage calculation event should contain finalization data
    And The social security event Co2ContributionsCalculatedPublicEvent should contain data for the company
    And The social security event SocialSecurityCalculationsAddedToDmfaDeclarationsPublicEvent should contain data for the company
    And The calculation added event should contain the correct data
    And The social security event EmployerSocialSecurityCalculationFinalizedPublicEvent should contain data for the company
    And The finalized event should contain the correct data

Verify that after the wage calculation is finalized, the social security event contains the correct data for an employee with a Wage Scale
    [Documentation]    Verify that the after the wage calculation is finalized, the social security event contains the correct data for an employee with a Wage Scale
    [Tags]  C_5800   EmployerSocialSecurityPublicEvent   Finalization   WhiteCollar  WageScale  Regression  Pulsar
    Given I have created a company, an employee and an agreement with a wage scale
    When I finalize the wage calculation
    Then The wage calculation event should contain finalization data
    And The social security event SocialSecurityCalculationsAddedToDmfaDeclarationsPublicEvent should contain data for the company
    And The calculation added event should contain the correct data
    And The social security event EmployerSocialSecurityCalculationFinalizedPublicEvent should contain data for the company
    And The finalized event should contain the correct data

Verify that after the wage calculation is finalized, the social security event contains the correct data for a Flexi employee
    [Documentation]    Verify that the after the wage calculation is finalized, the social security event contains the correct data for a Flexi employee
    [Tags]  C_5801  EmployerSocialSecurityPublicEvent   Finalization   Flexi  Regression  Pulsar
    Given I have created a company, a flexi employee and an agreement
    When I finalize the wage calculation
    Then The wage calculation event should contain finalization data
    And The social security event SocialSecurityCalculationsAddedToDmfaDeclarationsPublicEvent should contain data for the company
    And The calculation added event should contain the correct data
    And The social security event EmployerSocialSecurityCalculationFinalizedPublicEvent should contain data for the company
    And The finalized event should contain the correct data

Verify that after the wage calculation is finalized, the social security event contains the correct data for a managing director with a company car
    [Documentation]    Verify that the after the wage calculation is finalized, the social security event contains the correct data for a managing director with a company car
    [Tags]  C_5802   EmployerSocialSecurityPublicEvent   Finalization   ManagingDirector   CompanyCar  Regression  Pulsar
    Given I have created a company, a managing director with a company car
    When I finalize the wage calculation
    Then The wage calculation event should contain finalization data
    And The social security event SocialSecurityCalculationsAddedToDmfaDeclarationsPublicEvent should contain data for the company
    And The calculation added event should contain the correct data
*** Keywords ***
Pulsar cleanup
    ${pulsar_client}=  Open Pulsar Client  allow_log=True
    Clean up  env=${ENV}  pulsar_client=${pulsar_client}
    ${pulsar_client}=  Open Pulsar Client
    Set Suite Variable  ${pulsar_client}  ${pulsar_client}

I have created a company, an employee and a agreement
    ${wage_period_end_date}=    Get Date   month=1   day=31
    ${c}=    Create Base Setup  client=${client}  prefix=tst   wage_validation_end_date=${wage_period_end_date}   
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${start_date}   ${c}[2]
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable   ${agreement_type}  WHITE_COLLAR
    Set Suite Variable   ${wage_period_end_date}   ${wage_period_end_date}
    Log Dictionary  ${result}[wage_validation]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[person][person_id]
    Should Not Be Empty  ${result}[company][company_id]
    Should Not Be Empty  ${result}[agreement][agreement_id]
    Should Not Be Empty   ${result}[company][contract_ess_reference]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty

I have created a company, an employee and an agreement with a company car
    ${random_car_reference}=    Random Car Reference
    ${wage_period_end_date}=    Get Date   month=1   day=31
    ${c}=    Create Base Setup  client=${client}
    ...    prefix=dmfa
    ...    wage_validation_end_date=${wage_period_end_date}
    ...    with_company_car=True   company_car_ess_reference=${random_car_reference}   fuel_type=DIESEL
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${start_date}   ${c}[2]
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable   ${agreement_type}  WHITE_COLLAR
    Set Suite Variable   ${wage_period_end_date}   ${wage_period_end_date}
    Log Dictionary  ${result}[wage_validation]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[person][person_id]
    Should Not Be Empty  ${result}[company][company_id]
    Should Not Be Empty  ${result}[agreement][agreement_id]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty

I have created a company, a flexi employee and an agreement
    ${start_date}  Get Date  month=7  day=1
    ${end_date}    Get Date  month=7  day=31
    ${c}=   Create Base Setup  client=${client}  prefix=fltst
    ...    start_date=${start_date}  end_date=${end_date}
    ...    wage_validation_end_date=${end_date}  company_end_date=${EMPTY}  is_flexi=True
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${start_date}   ${c}[2]
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable   ${agreement_type}   FLEXI
    Set Suite Variable   ${wage_period_end_date}   ${end_date}
    Log Dictionary  ${result}[wage_validation]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[person][person_id]
    Should Not Be Empty  ${result}[company][company_id]
    Should Not Be Empty  ${result}[agreement][agreement_id]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty

I have created a company, a managing director with a company car
    ${wage_period_end_date}=    Get Date   month=1   day=31
    ${random_car_reference}=    Random Car Reference
    ${c}=    Create Base Setup  client=${client}  prefix=mdtst
    ...    agreement_type=managing_director
    ...    wage_validation_end_date=${wage_period_end_date}
    ...    with_company_car=True   company_car_ess_reference=${random_car_reference}   fuel_type=DIESEL
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${start_date}   ${c}[2]
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable   ${agreement_type}  MANAGING_DIRECTOR
    Set Suite Variable   ${wage_period_end_date}   ${wage_period_end_date}
    Log Dictionary  ${result}[wage_validation]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[person][person_id]
    Should Not Be Empty  ${result}[company][company_id]
    Should Not Be Empty  ${result}[agreement][agreement_id]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty

I have created a company, an employee and an agreement with a wage scale
    ${wage_period_end_date}=    Get Date   month=1   day=31
    ${c}=    Create Base Setup  client=${client}  prefix=wtst   wage_validation_end_date=${wage_period_end_date}   wage_category_name=D
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${start_date}   ${c}[2]
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable   ${agreement_type}  WHITE_COLLAR
    Set Suite Variable   ${wage_period_end_date}   ${wage_period_end_date}
    Log Dictionary  ${result}[wage_validation]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[person][person_id]
    Should Not Be Empty  ${result}[company][company_id]
    Should Not Be Empty  ${result}[agreement][agreement_id]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty

I finalize the wage calculation
    ${r}=  Complete Wage Calculation   factory=${factory}
    ...    setup=${result}   end_date=${wage_period_end_date}   start_date=${start_date}
    Should Not Be Empty   ${r}   msg='Wage finalization failed'
    Log Dictionary   ${r}
    Set Suite Variable   ${event_result}   ${r}

The wage calculation event should contain finalization data
    Log Dictionary   ${event_result}
    Should Not Be Empty   ${event_result}[periods_processed]
    Should Contain Any  ${event_result}[periods_processed][0][finalized_status]    FINALIZED
    ${r}=   Get Wage Calculation Event   client=${client}
    ...    wage_calculation_id=${result}[wage_validation][results][0][wageCalculationId]
    ...    event_type=WageCalculationFinalizedPublicEvent
    ...    event_name=finalized-wage-calculation-v6
    Log Dictionary   ${r}
    ${length}=  Get Length   ${r}
    Should Be True   ${length} > 0    msg=There should be at least one wage calculation finalized event for the wage calculation
    Set Suite Variable  ${wage_result}   ${r}[payload]

The integration event contains the correct data
    ${r}=   Get Integration Event For Calculation   client=${client}  wage_calculation_id=${result}[wage_validation][results][0][wageCalculationId]
    Log List   ${r}
    ${length}=  Get Length   ${r}
    Should Be True   ${length} > 0    msg=There should be at least one integration event for the wage calculation
    FOR  ${event}  IN  @{r}
        Log List   ${event}[payload][employerSocialSecurityCalculations]
        FOR  ${calculation}  IN  @{event}[payload][employerSocialSecurityCalculations]
            Log List   ${calculation}[directlyAssignedDeductions]
            FOR  ${deduction}  IN  @{calculation}[directlyAssignedDeductions]
                ${deductions}=   Transpose  ${calculation}[directlyAssignedDeductions][0][justifications]
                Log List   ${deductions}
            END
        END
    END

The social security event ${event_type} should contain data for the company
    Sleep  2s  #Wait for the pulsar message to be sent
    ${r}=  Pulsar Event Reader For Ess Ref  pulsar_client=${pulsar_client}  env=${ENV}  event_name=${event_type}  ess_reference=${result}[company][company_id]
    ${length}=  Get Length  ${r}
    Should Be True  ${length}>0  msg= No Pulsar message found found for companyId: ${result}[company][company_id]
    Log List  ${r}
    ${dmfa_result}=  Filter In Pulsar Event  pulsar_event=${r}  ess_ref=${result}[company][company_id]  filtered_event_type=${event_type}
    ${length}=  Get Length  ${dmfa_result}
    Should Be True  ${length}>0  msg="No pulsar event found for event type: ${event_type}"
    Set Suite Variable  ${dmfa_result}  ${dmfa_result}
    Log Dictionary   ${dmfa_result}

The calculation added event should contain the correct data
    Log Dictionary  ${wage_result}
    Log Dictionary   ${dmfa_result}
    Should Be Equal  ${wage_result}[finalizationId]   ${dmfa_result}[payload][processId]  msg=The processId should be the same as the wage calculation finalizationId
    IF  """${agreement_type}""" == "WHITE_COLLAR"
        Log Dictionary   ${dmfa_result}[payload][dmfaDeclarations][0][employeeSocialSecurityCalculations][0][workerRecords][0]
        Log Dictionary   ${wage_result}[employeeSocialSecurity][workerRecords][0]
    END

The finalized event should contain the correct data
    Log Dictionary   ${wage_result}
    Log Dictionary   ${dmfa_result}[payload][workerRecord]
    ${check}=   Check Redistributions Sum Matches  ${dmfa_result}[payload][workerRecord]
    Should Be True   ${check}    msg=The sum of all the amounts in the redistributions should match the amount of the contribution
    FOR  ${contribution}  IN  @{dmfa_result}[payload][workerRecord][contributions]
        Log Dictionary   ${contribution}
        Should Not Be Empty  ${contribution}[redistributions]   msg=No redistributions found for contribution
    END