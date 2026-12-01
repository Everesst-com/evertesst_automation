*** Settings ***
Documentation     Tests for Wage Calculation Events.
Resource   tests/resources/pulsar.resource
Resource   resources/wages.resource

Test Setup  Pulsar cleanup
Test Teardown  Close Pulsar Client  ${pulsar_client}

*** Variables ***
${client}
${report_created}
${result}
${factory}
${agreement}
${company}
${event_result}
${start_date}
${end_date}

*** test cases ***
Verify that the wage calculation event is generated with company car data
    [Documentation]    Verify that the wage calculation event is generated with company car data is present.
    [Tags]  C_5784   CalculationEvents   CompanyCar   WhiteCollar  Pulsar  PYP-5058
    Given I have created a company, an employee and an agreement with company car
    When The pulsar WageCalculationCalculatedPublicEvent event should contain data with reference ${result}[company][company_ess_reference]
    And The WageCalculationCalculatedPublicEvent payload should contain the fields subtotals, grossInCash, grossInKind, grossTotal
    Then The wage calculation event should contain company car data

Verify that the WageCalculationFinalizedPublicEvent is generated after finalization.
    [Documentation]   Verify that the WageCalculationFinalizedPublicEvent is generated after finalization.
    [Tags]  C_5785  CalculationEvents   Finalization   WhiteCollar  Pulsar  PYP-5058
    Given I have created a company, an employee and an agreement with an end date
    When I finalize the wages for the employee
    Then The pulsar WageCalculationFinalizedPublicEvent event should contain data with reference ${result}[company][company_id]
    And The WageCalculationFinalizedPublicEvent payload should contain the fields subtotals, grossInCash, grossInKind, grossTotal

Verify that the invalid wage calculation is triggered when there is an invalid wage element
    [Documentation]   Verify that the invalid wage calculation is triggered when there is an invalid wage element.
    [Tags]  C_5786   CalculationEvents   InvalidWageCalculation   WhiteCollar  Regression  Pulsar  PYP-5058
    Given I will create a company, an employee and an agreement with an invalid wage element
    When The pulsar InvalidWageCalculationCalculatedPublicEvent event should contain data with reference ${result}[company][company_ess_reference]
    And The InvalidWageCalculationCalculatedPublicEvent payload should not contain the field subtotals, grossInCash, grossInKind, grossTotal
    Then The invalid wage result should contain the calculationTimestamp

Verify that when I change a finalized wage, a new wage calculation event is triggered and after finalization, the event contains finalization data
    [Documentation]  Verify that when I change a finalized wage, a new wage calculation event is triggered.
    [Tags]  C_6485   CalculationEvents   Correction   WhiteCollar  Regression  Pulsar  PYP-5058
    Given I have created a company, an employee and an agreement with an end date
    And I finalize the wages for the employee
    And The pulsar WageCalculationFinalizedPublicEvent event should contain data with reference ${result}[company][company_ess_reference]
    And The WageCalculationFinalizedPublicEvent payload should contain the fields subtotals, grossInCash, grossInKind, grossTotal
    And The Wage event should contain the calculationTimestamp
    When I change the basic wage of the agreement
    And The pulsar WageCalculationCalculatedPublicEvent event should contain data with reference ${result}[company][company_ess_reference]
    And The Wage event should contain the calculationTimestamp
    Then I finalize the wage calculation again
    And The pulsar WageCalculationFinalizedPublicEvent event should contain data with reference ${result}[company][company_ess_reference]
    And The WageCalculationFinalizedPublicEvent payload should contain the fields subtotals, grossInCash, grossInKind, grossTotal
    And The Wage event should contain the calculationTimestamp

Check if I create a Full time employee for the company, the public events contain data for the agreement type STRUCTURAL_EMPLOYEE_AGREEMENT
    [Documentation]    Check if I can create a full time employee for the company.
    [Tags]  C_5816  Regression  Pulsar  PYP-5058
    Given I create a company, an employee and an contract for that employee
    Then The pulsar WageCalculationCalculatedPublicEvent event should contain data with reference ${result}[company][company_ess_reference]
    And The WageCalculationCalculatedPublicEvent payload should contain the fields subtotals, grossInCash, grossInKind, grossTotal
    And The events contains data for the agreement type STRUCTURAL_EMPLOYEE_AGREEMENT
    And The event contains the salesRepresentative flag set to False

Check if I create a Full time employee for the company with a company car, the public events contain data for the agreement type STRUCTURAL_EMPLOYEE_AGREEMENT
    [Documentation]    Check if I can create a full time employee for the company with a company car.
    [Tags]   C_5817  CompanyCar  Regression  Pulsar  PYP-5058
    Given I have created a company, an employee and an agreement with company car
    Then The pulsar WageCalculationCalculatedPublicEvent event should contain data with reference ${result}[company][company_ess_reference]
    And The WageCalculationCalculatedPublicEvent payload should contain the fields subtotals, grossInCash, grossInKind, grossTotal
    And The events contains data for the agreement type STRUCTURAL_EMPLOYEE_AGREEMENT

Check if I can create a FLEXI employee for the company
    [Documentation]    Check if I can create a flexi employee for the company.
    [Tags]   C_5818  Regression  Pulsar  PYP-5058
    Given I have created a company, an employee and a flexi agreement
    Then The pulsar WageCalculationCalculatedPublicEvent event should contain data with reference ${result}[company][company_ess_reference]
    And The WageCalculationCalculatedPublicEvent payload should contain the fields subtotals, grossInCash, grossInKind, grossTotal
    And The events contains data for the agreement type OCCASIONAL_EMPLOYEE_AGREEMENT

Check if I can create a company, employee and contract for a Managing Director
    [Documentation]    Check if I can create a company, employee and contract for a Managing Director.
    [Tags]  C_5819   Regression  Pulsar  PYP-5058
    Given I have created a company, an employee and an agreement for a managing director with a company car
    Then The pulsar WageCalculationCalculatedPublicEvent event should contain data with reference ${result}[company][company_ess_reference]
    And The WageCalculationCalculatedPublicEvent payload should contain the fields subtotals, grossInCash, grossInKind, grossTotal
    And The events contains data for the agreement type MANAGING_DIRECTOR_AGREEMENT

Check if when I create a sales representative employee for the company, the public events contains the correct data
    [Documentation]    Check if when I create a sales representative employee for the company, 
    ...    the public events contain data for the agreement type STRUCTURAL_EMPLOYEE_AGREEMENT and the salesRepresentative flag is set to true.
    [Tags]  C_14849   Regression  Pulsar  salesRepresentative  PYP-5058
    Given I have created a company, an employee and an agreement and sales representative flag set to true
    And The pulsar WageCalculationCalculatedPublicEvent event should contain data with reference ${result}[company][company_ess_reference]
    And The WageCalculationCalculatedPublicEvent payload should contain the fields subtotals, grossInCash, grossInKind, grossTotal
    And The events contains data for the agreement type STRUCTURAL_EMPLOYEE_AGREEMENT
    And The event contains the salesRepresentative flag set to True
    When I finalize the wages for the employee
    Then The pulsar WageCalculationFinalizedPublicEvent event should contain data with reference ${result}[company][company_ess_reference]
    And The WageCalculationFinalizedPublicEvent payload should contain the fields subtotals, grossInCash, grossInKind, grossTotal
    And The events contains data for the agreement type STRUCTURAL_EMPLOYEE_AGREEMENT
    And The pulsar PayslipCreatedPublicEvent event should contain data with reference ${result}[company][company_ess_reference]
    And The event contains the salesRepresentative flag set to True
    And The PayslipCreatedPublicEvent payload should not contain the field subtotals, grossInCash, grossInKind, grossTotal

Check if when I create a sales representative employee for the company for Joint Committee 100, the public events contains the correct data
    [Documentation]    Check if when I create a sales representative employee for the company, 
    ...    the public events contain data for the agreement type STRUCTURAL_EMPLOYEE_AGREEMENT and the salesRepresentative flag is set to true.
    [Tags]  C_14850   Regression  Pulsar  salesRepresentative  PYP-5058
    Given I have created a company, an employee and an agreement and sales representative flag set to true for Joint Committee 100
    And The pulsar WageCalculationCalculatedPublicEvent event should contain data with reference ${result}[company][company_ess_reference]
    And The WageCalculationCalculatedPublicEvent payload should contain the fields subtotals, grossInCash, grossInKind, grossTotal
    And The events contains data for the agreement type STRUCTURAL_EMPLOYEE_AGREEMENT
    And The event contains the salesRepresentative flag set to True
    When I finalize the wages for the employee
    Then The pulsar WageCalculationFinalizedPublicEvent event should contain data with reference ${result}[company][company_ess_reference]
    And The events contains data for the agreement type STRUCTURAL_EMPLOYEE_AGREEMENT
    And The pulsar PayslipCreatedPublicEvent event should contain data with reference ${result}[company][company_ess_reference]
    And The event contains the salesRepresentative flag set to True
    And The PayslipCreatedPublicEvent payload should not contain the field subtotals, grossInCash, grossInKind, grossTotal

*** Keywords ***
I have created a company, an employee and an agreement with company car
    ${wage_period_end_date}=  Get Date   month=1   day=31
    ${random_car_reference}=    Random Car Reference
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=evt
    ...    with_company_car=True
    ...    company_car_ess_reference=${random_car_reference}
    ...    fuel_type=ELECTRIC
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty
    Set Test Variable  ${wage_period_end_date}  ${wage_period_end_date}

I have created a company, an employee and an agreement and sales representative flag set to true
    ${start_date}=  Get Date  day=1  month=1  year=2025
    ${wage_period_end_date}=  Get Date   month=1   day=31  year=2025
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=evt
    ...    sales_representative=True
    ...    start_date=${start_date}
    ...    wage_validation_end_date=${wage_period_end_date}
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty
    Set Test Variable  ${wage_period_end_date}  ${wage_period_end_date}

I have created a company, an employee and an agreement and sales representative flag set to true for Joint Committee ${joint_committee}
    ${wage_period_end_date}=  Get Date   month=1   day=31
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=evt
    ...    sales_representative=True
    ...    joint_committee=${joint_committee}
    ...    wage_type=HOURLY_WAGE
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty
    Set Test Variable  ${wage_period_end_date}  ${wage_period_end_date}

I create a company, an employee and an contract for that employee
    ${wage_period_end_date}=  Get Date   month=1   day=31
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=tst
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty
    Set Test Variable  ${wage_period_end_date}  ${wage_period_end_date}

I have created a company, an employee and a flexi agreement
    ${wage_period_end_date}=  Get Date   month=1   day=31
    ${start_date}  Get Date  month=1  day=1
    ${end_date}    Get Date  month=3  day=31
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=flxtst  
    ...    start_date=${start_date}
    ...    end_date=${end_date}
    ...    wage_validation_end_date=${end_date}
    ...    company_end_date=${EMPTY}  is_flexi=True
    Set Test Variable    ${result}   ${c}[1]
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
    Should Not Be Empty  ${result}[wage_validation][results]  msg=The wage validation results should not be empty
    Set Test Variable  ${wage_period_end_date}  ${wage_period_end_date}

I have created a company, an employee and an agreement for a managing director with a company car
    ${wage_period_end_date}=  Get Date   month=1   day=31
    ${random_car_reference}=    Random Car Reference
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=mdtst   
    ...    agreement_type=managing_director
    ...    with_company_car=True   
    ...    company_car_ess_reference=${random_car_reference}
    ...    fuel_type=DIESEL
    Set Test Variable    ${result}   ${c}[1]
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
    Set Test Variable  ${wage_period_end_date}  ${wage_period_end_date}

I check the wage calculation events
    Should Not Be Empty   ${result}[wage_validation]
    Log Dictionary   ${result}[wage_validation][results][0]
    ${r}=   Get Wage Calculation Event   client=${client}  wage_calculation_id=${result}[wage_validation][results][0][wageCalculationId]
    ...    event_type=WageCalculationCalculatedPublicEvent  event_name=wage-calculation-v3
    Set Test Variable   ${event_result}   ${r}

The wage calculation event should contain company car data
    Log List    ${events}
    #Should Not Be Empty   ${event_result}[payload][wageCalculationProfile][agreements][0][agreementCompanyCars][0][agreementCompanyCars][0][essReference]
    Log Dictionary  ${events}[0][payload][wageCalculationProfile]
    Should Not Be Empty   ${events}[0][payload][wageCalculationProfile]
    Capture Created Data    wage_calculation_wageCalculationProfile   ${events}[0][payload][wageCalculationProfile]

I have created a company, an employee and an agreement with an end date
    ${wage_period_end_date}=    test_helpers.Get Date   month=1   day=31
    ${c}=  Create Base Setup   client=${client}  prefix=evt  wage_validation_end_date=${wage_period_end_date}   
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Set Test Variable    ${start_date}   ${c}[2]
    Set Test Variable    ${wage_period_end_date}   ${wage_period_end_date}
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]

I will create a company, an employee and an agreement with an invalid wage element
    ${start_date}=  Get Date   month=1   day=1
    ${wage_period_end_date}=    Get Date   month=1   day=31
    ${random_company_reference}=    Random Reference    prefix=evt
    ${random_person_reference}=    Random Reference    prefix=wevt
    ${c}=  Create Invalid Setup   client=${client}  start_date=${start_date}
    ...    company_ess_ref=${random_company_reference}  person_ess_ref=${random_person_reference}
    Log Dictionary  ${c}[1]
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Set Test Variable    ${start_date}   ${c}[2]
    Set Test Variable    ${wage_period_end_date}  ${wage_period_end_date}
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    
I change the basic wage of the agreement
    ${r}=   Change Basic Wage For Agreement   factory=${factory}
    ...    agreement_ess_ref=${result}[agreement][agreement_ess_reference]   new_wage=1000
    Should Not Be Empty   ${r}

The invalid wage result should contain the calculationTimestamp
    Log Dictionary  ${events}[0][payload]
    Should Not Be Empty  ${events}[0][payload][wageCalculationTimestamp]
    Log  ${events}[0][payload][wageCalculationTimestamp]

The Wage event should contain the calculationTimestamp
    Log Dictionary  ${events}[0][payload]
    Should Not Be Empty  ${events}[0][payload][wageCalculationTimestamp]
    Log  ${events}[0][payload][wageCalculationTimestamp]

The events contains data for the agreement type ${agreement_type}
    ${result}=  Check Wages Calculation Event For Agreement Type   events=${events}   agreement_type=${agreement_type}
    Should Be True   ${result}  msg="No wage calculation event found with agreement type ${agreement_type}"

The event contains the salesRepresentative flag set to False
    FOR    ${event}    IN    @{events}
        Log Dictionary  ${event}[payload]
        ${data}=  Find object by key  ${event}[payload]  salesRepresentative
        Log  ${data}
        Should Be Equal As Strings  ${data}  False
    END

The event contains the salesRepresentative flag set to True
    FOR    ${event}    IN    @{events}
        Log Dictionary  ${event}[payload]
        ${data}=  Find object by key  ${event}[payload]  salesRepresentative
        Log  ${data}
        Should Be Equal As Strings  ${data}  True
    END
