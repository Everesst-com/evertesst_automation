*** Settings ***
Documentation     Tests for public events for different employment types.

Resource   tests/resources/pulsar.resource

Test Setup  Pulsar cleanup
Test Teardown  Close Pulsar Client  ${pulsar_client}

Library        resources/test_helpers.py
Library        resources/test_helpers_wages.py
Library        actions/event_catalog.py
Library        utils/json_helpers.py
Library        ExceptionTracebackListener.py   ${report_created}   ERROR

*** Variables ***
${pulsar_client}
${client}
${ENV}
${result}
${report_created}
${factory} 
${wage_result}
${wage_validation_end_date}
${start_date}
${event_data}

*** Test Cases ***
Verify that all the public events are generated for a basic white collar employee after wage finalization
    [Documentation]  This test will check if we have all the events after a wage finalization
    [Tags]  C_6003  WhiteCollar   PublicEvents  Regression  Pulsar
    Given I create a company, an employee and a white collar contract for that employee
    And The pulsar CompanyOnboardingApprovedPublicEvent events should contain data for the company
    And The pulsar ContractValidatedPublicEvent events should contain data for the company
    And The pulsar CompanyOnboardingCompletedWithoutTodosPublicEvent events should contain data for the company
    And The pulsar StructuralEmployeeAgreementValidatedPublicEvent events should contain data for the company
    And The pulsar WageCalculationCalculatedPublicEvent events should contain data for the company  timeout_seconds=10  break_on_first_occurrence=${True}
    And The Wage event should contain the calculationTimestamp
    And The pulsar PersonValidatedPublicEvent event should contain data for the employee
    And The pulsar BasicWagesValidatedPublicEvent event should contain data for the employee
    And The pulsar ImposedGrossWageElementsValidatedPublicEvent event should contain data for the employee
    When I finalize the wages for the employee
    And I trigger the individual account for the calendar year 2024
    Then The wage calculation event should contain data
    And The Wage document public events should contain data
    And The settlements event should contain data
    And The pulsar WageCalculationFinalizedPublicEvent events should contain data for the company
    And The Wage event should contain the calculationTimestamp
    And The pulsar EmployerSocialSecurityCalculationFinalizedPublicEvent events should contain data for the company
    And The pulsar FinprofDeclarationIdentifiedPublicEvent events should contain data for the company
    And The pulsar WageFinalizationInvoiceabilityCreatedPublicEvent events should contain data for the company
    And The pulsar IndividualAccountCreatedPublicEvent event should contain data for the employee
    And The pulsar CalendarPrioritizedPublicEvent event should contain data for the employee
    And The pulsar PayslipCreatedPublicEvent event should contain data for the employee

Verify that all the public events are generated for a basic white collar employee with company car after wage finalization
    [Documentation]  This test will check if we have all the events after a wage finalization for a white collar employee with a company car
    [Tags]  C_8427   WhiteCollar   CompanyCar  PublicEvents  Regression  Pulsar
    Given I create a company, an employee and a white collar contract with company car for that employee
    And The pulsar CompanyOnboardingApprovedPublicEvent events should contain data for the company
    And The pulsar CompanyOnboardingCompletedWithoutTodosPublicEvent events should contain data for the company
    And The pulsar CompanyCarValidatedPublicEvent events should contain data for the company
    And The pulsar ContractValidatedPublicEvent events should contain data for the company
    And The pulsar AssignedCompanyCarsValidatedPublicEvent events should contain data for the company
    And The pulsar StructuralEmployeeAgreementValidatedPublicEvent events should contain data for the company
    And The pulsar PersonValidatedPublicEvent event should contain data for the employee
    And The pulsar BasicWagesValidatedPublicEvent event should contain data for the employee
    And The pulsar ImposedGrossWageElementsValidatedPublicEvent event should contain data for the employee
    When I finalize the wages for the employee
    And I trigger the individual account for the calendar year 2024
    Then The wage calculation event should contain data
    And The Wage document public events should contain data
    And The settlements event should contain data
    And The pulsar WageCalculationFinalizedPublicEvent events should contain data for the company
    And The pulsar SocialSecurityCalculationsAddedToDmfaDeclarationsPublicEvent events should contain data for the company
    And The pulsar EmployerSocialSecurityCalculationFinalizedPublicEvent events should contain data for the company
    And The pulsar FinprofDeclarationIdentifiedPublicEvent events should contain data for the company
    And The pulsar WageFinalizationInvoiceabilityCreatedPublicEvent events should contain data for the company
    And The pulsar PayslipCreatedPublicEvent event should contain data for the employee
    And The pulsar Co2ContributionsCalculatedPublicEvent event should contain data for the employee
    And The pulsar VacationCertificateCurrentServiceYearCreatedPublicEvent event should contain data for the employee
    And The pulsar CalendarPrioritizedPublicEvent event should contain data for the employee
    And The pulsar IndividualAccountCreatedPublicEvent event should contain data for the employee

Verify that the different public events are generated for a basic white collar employee with debts after wage finalization
    [Documentation]  This test will check if we have all the events after a wage finalization for a white collar employee with debts
    [Tags]  C_8456   WhiteCollar   debts  PublicEvents  Regression  Pulsar
    Given I create a company, an employee and a white collar contract for that employee
    And I create a debt for the person with mannerOfCalculationWithScales and juridicalProcedure activeWageDelegation
    And The pulsar CompanyOnboardingApprovedPublicEvent events should contain data for the company
    And The pulsar CompanyOnboardingCompletedWithoutTodosPublicEvent events should contain data for the company
    And The pulsar ContractValidatedPublicEvent events should contain data for the company
    And The pulsar PersonValidatedPublicEvent event should contain data for the employee
    And The pulsar StructuralEmployeeAgreementValidatedPublicEvent events should contain data for the company
    And The pulsar BasicWagesValidatedPublicEvent event should contain data for the employee
    And The pulsar ImposedGrossWageElementsValidatedPublicEvent event should contain data for the employee
    When I finalize the wages for the employee
    And I trigger the individual account for the calendar year 2024
    Then The wage calculation event should contain data
    And The Wage document public events should contain data
    And The settlements event should contain data
    And The pulsar WageCalculationFinalizedPublicEvent events should contain data for the company
    And The pulsar EmployerSocialSecurityCalculationFinalizedPublicEvent events should contain data for the company
    And The pulsar FinprofDeclarationIdentifiedPublicEvent events should contain data for the company
    And The pulsar WageFinalizationInvoiceabilityCreatedPublicEvent events should contain data for the company
    And The pulsar PayslipCreatedPublicEvent event should contain data for the employee
    And The pulsar CalendarPrioritizedPublicEvent event should contain data for the employee
    And The pulsar IndividualAccountCreatedPublicEvent event should contain data for the employee
    And The pulsar SettlementForPersonCreatedPublicEvent event should contain data for the employee

Verify that all the public events are generated for a basic Blue collar employee after wage finalization
    [Documentation]  This test will check if we have all the events after a wage finalization
    [Tags]  C_6004  BlueCollar   PublicEvents  Regression  Pulsar
    Given I create a company, an employee and a blue collar contract for that employee
    And The pulsar CompanyOnboardingApprovedPublicEvent events should contain data for the company
    And The pulsar CompanyOnboardingCompletedWithoutTodosPublicEvent events should contain data for the company
    And The pulsar StructuralEmployeeAgreementValidatedPublicEvent events should contain data for the company
    And The pulsar PersonValidatedPublicEvent event should contain data for the employee
    And The pulsar CalendarPrioritizedPublicEvent event should contain data for the employee
    And The pulsar BasicWagesValidatedPublicEvent event should contain data for the employee
    And The pulsar ImposedGrossWageElementsValidatedPublicEvent event should contain data for the employee
    When I finalize the wages for the employee
    And I trigger the individual account for the calendar year 2024
    Then The wage calculation event should contain data
    And The Wage document public events should contain data
    And The financial declaration event should contain data
    And The settlements event should contain data
    And The pulsar WageCalculationFinalizedPublicEvent events should contain data for the company
    And The pulsar EmployerSocialSecurityCalculationFinalizedPublicEvent events should contain data for the company
    And The pulsar FinprofDeclarationIdentifiedPublicEvent events should contain data for the company
    And The pulsar WageFinalizationInvoiceabilityCreatedPublicEvent events should contain data for the company
    And The pulsar IndividualAccountCreatedPublicEvent event should contain data for the employee
    And The pulsar CalendarPrioritizedPublicEvent event should contain data for the employee
    And The pulsar PayslipCreatedPublicEvent event should contain data for the employee

Verify that the different public events are generated for a Flexi employee after wage finalization
    [Documentation]  This test will check if we have all the events after a wage finalization
    [Tags]  C_6005  Flexi   PublicEvents  Regression  Pulsar
    Given I create a company, an employee and a flexi contract for that employee
    And The pulsar CompanyOnboardingApprovedPublicEvent events should contain data for the company
    And The pulsar CompanyOnboardingCompletedWithoutTodosPublicEvent events should contain data for the company
    And The pulsar OccasionalEmployeeAgreementValidatedPublicEvent events should contain data for the company
    And The pulsar PersonValidatedPublicEvent event should contain data for the employee
    When I finalize the wages for the employee
    And I trigger the individual account for the calendar year ${None}
    Then The wage calculation event should contain data
    And The Wage document public events should contain data
    And The pulsar PayslipCreatedPublicEvent event should contain data for the employee
    And The pulsar VacationBalanceCalculatedForEmployeePublicEvent event should contain data for the employee
    And The pulsar WageCalculationFinalizedPublicEvent events should contain data for the company
    And The pulsar FinprofDeclarationIdentifiedPublicEvent events should contain data for the company

Verify that the different public events are generated for a Managing Director after wage finalization
    [Documentation]  This test will check if we have all the events after a wage finalization
    [Tags]  C_6006  ManagingDirector   PublicEvents  Regression
    Given I create a company, an employee and an Managing Director contract for that employee
    And The pulsar CompanyOnboardingApprovedPublicEvent events should contain data for the company
    And The pulsar CompanyOnboardingCompletedWithoutTodosPublicEvent events should contain data for the company
    And The pulsar ManagingDirectorAgreementValidatedPublicEvent events should contain data for the company
    And The pulsar PersonValidatedPublicEvent event should contain data for the employee
    And The pulsar ImposedGrossWageElementsValidatedPublicEvent event should contain data for the employee
    When I finalize the wages for the employee
    Then The wage calculation event should contain data
    And The Wage document public events should contain data
    And The pulsar RemunerationSlipCreatedPublicEvent event should contain data for the employee
    And The pulsar WageCalculationFinalizedPublicEvent events should contain data for the company
    And The pulsar SocialSecurityCalculationsAddedToDmfaDeclarationsPublicEvent events should contain data for the company
    And The pulsar WageFinalizationInvoiceabilityCreatedPublicEvent events should contain data for the company
    And The pulsar FinprofDeclarationIdentifiedPublicEvent events should contain data for the company

*** Keywords ***
I create a company, an employee and a white collar contract for that employee
    ${start_date}=  Get Date  year=2024   month=1   day=1
    ${end_date}=  Get Date  year=2025   month=4  day=4  
    ${wage_validation_end_date}=  Get Date  year=2025   month=4  day=30
    ${c}=  Create Base Setup  client=${client}  prefix=evt  start_date=${start_date}
    ...    end_date=${end_date}   wage_validation_end_date=${wage_validation_end_date}  company_end_date=${EMPTY}
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable    ${start_date}   ${c}[2]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[person][person_id]
    Should Not Be Empty  ${result}[company][company_id]
    Should Not Be Empty  ${result}[agreement][agreement_id]
    Set Suite Variable  ${wage_validation_end_date}  ${wage_validation_end_date}
    Set Suite Variable  ${start_date}  ${start_date}

I create a company, an employee and a white collar contract with company car for that employee
    ${random_car_reference}=    Random Car Reference
    ${start_date}=  Get Date  year=2024   month=1   day=1
    ${end_date}=  Get Date  year=2025   month=4  day=4  
    ${wage_validation_end_date}=  Get Date  year=2025   month=4  day=30
    ${c}=  Create Base Setup  client=${client}  prefix=evt  start_date=${start_date}
    ...    with_company_car=True  company_car_ess_reference=${random_car_reference}  
    ...    fuel_type=ELECTRIC   end_date=${end_date}   
    ...    wage_validation_end_date=${wage_validation_end_date}  company_end_date=${EMPTY}
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable    ${start_date}   ${c}[2]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[person][person_id]
    Should Not Be Empty  ${result}[company][company_id]
    Should Not Be Empty  ${result}[agreement][agreement_id]
    Set Suite Variable  ${wage_validation_end_date}  ${wage_validation_end_date}
    Set Suite Variable  ${start_date}  ${start_date}

I create a company, an employee and a blue collar contract for that employee
    ${start_date}=  Get Date  year=2024   month=1   day=1
    ${end_date}=  Get Date  year=2025   month=4  day=4  
    ${wage_validation_end_date}=  Get Date  year=2025   month=4  day=30
    ${c}=  Create Base Setup  client=${client}  prefix=bcevt  start_date=${start_date}
    ...    end_date=${end_date}   wage_validation_end_date=${wage_validation_end_date}
    ...    company_end_date=${EMPTY}  nature_of_work=BLUE_COLLAR
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable    ${start_date}   ${c}[2]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[person][person_id]
    Should Not Be Empty  ${result}[company][company_id]
    Should Not Be Empty  ${result}[agreement][agreement_id]
    Set Suite Variable  ${wage_validation_end_date}  ${wage_validation_end_date}
    Set Suite Variable  ${start_date}  ${start_date}

I create a company, an employee and a flexi contract for that employee
    ${start_date}=  Get Date  month=4   day=1
    ${end_date}=  Get Date  month=4  day=30
    ${c}=  Create Base Setup  client=${client}  prefix=fltst  start_date=${start_date}
    ...    end_date=${end_date}  wage_validation_end_date=${end_date}
    ...    company_end_date=${EMPTY}  is_flexi=True
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable    ${start_date}   ${c}[2]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[person][person_id]
    Should Not Be Empty  ${result}[company][company_id]
    Should Not Be Empty  ${result}[agreement][agreement_id]
    Set Suite Variable  ${wage_validation_end_date}  ${end_date}
    Set Suite Variable  ${start_date}  ${start_date}

I create a company, an employee and an Managing Director contract for that employee
    ${start_date}=  Get Date  year=2026  month=1  day=1
    ${wage_validation_end_date}=  Get Date  year=2026   month=1  day=31
    ${c}=  Create Base Setup  client=${client}  prefix=mdtst  start_date=${start_date}
    ...    agreement_type=ManagingDirector  wage_validation_end_date=${wage_validation_end_date}
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable    ${start_date}   ${c}[2]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[person][person_id]
    Should Not Be Empty  ${result}[company][company_id]
    Should Not Be Empty  ${result}[agreement][agreement_id]
    Set Suite Variable  ${wage_validation_end_date}  ${wage_validation_end_date}
    Set Suite Variable  ${start_date}  ${start_date}

I create a debt for the person with ${mannerOfCalculation} and juridicalProcedure ${juridicalProcedure}
    ${startDate}=  Get Date  month=1  day=1
    ${debt_ess_reference}=  Random Reference  prefix=tstd
    ${debt}=  Create Debt For Person  client=${client}  person_ess_reference=${result}[person][person_ess_reference]
    ...    debt_ess_reference=${debt_ess_reference}
    ...    mannerOfCalculation=${mannerOfCalculation}
    ...    juridicalProcedure=${juridicalProcedure}  startDate=${startDate} 
    Log Dictionary  ${debt}

I finalize the wages for the employee
    ${r}=  Complete Wage Calculation   factory=${factory}  setup=${result}  end_date=${wage_validation_end_date}  start_date=${start_date}
    Should Not Be Empty  ${r}
    Set Suite Variable  ${wage_result}  ${r}

I trigger the individual account for the calendar year ${calendar_year}
    ${r}=  Trigger Individual Account  client=${client}  calendar_year=${calendar_year}

The wage calculation event should contain data
    ${event}=  Get Wage Calculation Event  client=${client}
    Should Not Be Empty  ${event}
    ${unique_events}=   Get Unique Events  events=${event}  reference=${result}[person][person_ess_reference]  reference_type=person
    Should Not Be Empty  ${unique_events}   msg=The wage calculation event should be generated and contain the reference of the employee
    Log List  ${unique_events}

The Wage document public events should contain data
    ${Topics}=  Get Topics
    FOR  ${topic}  IN  @{Topics}
        ${public_event} =  Get Wage Document Public Events  client=${client}  topic_name=${topic}
        ${unique_events}=   Get Unique Events  events=${public_event}  reference=${result}[person][person_ess_reference]  reference_type=person
        Log List  ${unique_events}
    END

The financial declaration event should contain data
    ${fiscal_events}=  Get Fiscal Declaration Events  client=${client}
    Should Not Be Empty  ${fiscal_events}
    ${unique_events}=   Get Unique Events  events=${fiscal_events}  reference=${result}[company][company_ess_reference]  reference_type=company
    Should Not Be Empty  ${unique_events}
    Log List  ${unique_events}

The settlements event should contain data
    ${settlement_events}=  Get Settlement Events  client=${client}
    Should Not Be Empty  ${settlement_events}
    ${unique_events}=   Get Unique Events  events=${settlement_events}  reference=${result}[company][company_ess_reference]  reference_type=company
    Should Not Be Empty  ${unique_events}
    Log List  ${unique_events}

The pulsar ${event} events should contain data for the company
    [Arguments]  ${timeout_milliseconds}=700   ${timeout_seconds}=2  ${break_on_first_occurrence}=${False}
    ${events}=  Pulsar Event Reader For Ess Ref  pulsar_client=${pulsar_client}  env=${ENV}  event_name=${event}  
    ...    ess_reference=${result}[company][company_ess_reference]  timeout_milliseconds=${timeout_milliseconds}  
    ...    timeout_seconds=${timeout_seconds}  break_on_first_occurrence=${break_on_first_occurrence}
    ${length}=  Get Length  ${events}
    Should Be True  ${length}>0  msg="No event found for company: ${result}[company][company_ess_reference]"
    Log List  ${events}
    ${result}=  Filter In Pulsar Event  pulsar_event=${events}  ess_ref=${result}[company][company_ess_reference]  filtered_event_type=${event}
    ${length}=  Get Length  ${result}
    Should Be True  ${length}>0  msg="No event found with type: ${event}"
    FOR  ${data}  IN  @{events}
        Log Dictionary  ${data}
    END
    Set Test Variable   ${event_data}  ${events}[0][payload]

The pulsar ${event} event should contain data for the employee
    [Arguments]  ${timeout_milliseconds}=700   ${timeout_seconds}=2
    ${events}=  Pulsar Event Reader For Ess Ref  pulsar_client=${pulsar_client}  env=${ENV}  
    ...    event_name=${event}  ess_reference=${result}[person][person_ess_reference]  timeout_milliseconds=${timeout_milliseconds}  
    ...    timeout_seconds=${timeout_seconds}
    ${length}=  Get Length  ${events}
    Should Be True  ${length}>0  msg="No pulsar event found for person with person ess_ref: ${result}[person][person_ess_reference]"
    Log List  ${events}
    ${result}=  Filter In Pulsar Event  pulsar_event=${events}  ess_ref=${result}[person][person_ess_reference]  filtered_event_type=${event}
    ${length}=  Get Length  ${result}
    Should Be True  ${length}>0  msg="No event found with type: ${event}"
    FOR  ${event}  IN  @{events}
        Log Dictionary  ${event}
    END

The Wage event should contain the calculationTimestamp
    Log Dictionary  ${event_data}
    Should Not Be Empty  ${event_data}[calculationTimestamp]
    Should Not Be Empty  ${event_data}[agreementType]
    Should Be Equal  ${event_data}[companyEssReference]  ${result}[company][company_ess_reference]  msg="The message is not for the correct company"