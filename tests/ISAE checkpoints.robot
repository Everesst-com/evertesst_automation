*** Settings ***
Documentation  Theses cases are build for the ISAE checkpoints
Resource       tests/resources/pulsar.resource
Resource       resources/wages.resource
Resource       resources/sftp.resource

Test Setup  Pulsar cleanup
Test Teardown  Close Pulsar Client  ${pulsar_client}

Library        resources/test_helpers_todos.py
Library        libraries/financial-allocation-service.py
Library        resources/test_helpers_vouchers.py


*** Variables ***
${setup}
${agreement_reference}
${allocation_result}
${before_test}

*** Test Cases ***
Verify that when there are no validation errors for a structural agreement all the required events are genereted
    [Tags]  C_15672  ISAE  E2E  PublicEvents  Pulsar  Regression
    Given I create a company and an agreement for a structural employee
    And I check something has arrived in the FTP folder of meal-vouchers-edenred  ${False}
    And I store the amount of files
    And I add bicycle allowance for 15 km
    And I add a cost allocation for the contract with 2 cost centres
    And The pulsar StructuralEmployeeAgreementValidatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar CompanyOnboardingApprovedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar BicycleAllowancesValidatedPublicEvent event should contain data with reference ${result}[company][company_ess_reference]
    And The pulsar ContractValidatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar ImposedGrossWageElementsValidatedPublicEvent events should contain data for the person with reference ${result}[person][person_ess_reference]
    And The pulsar BasicWagesValidatedPublicEvent events should contain data for the person with reference ${result}[person][person_ess_reference]
    And The pulsar PersonValidatedPublicEvent events should contain data for the person with reference ${result}[person][person_ess_reference]
    And The pulsar WageCalculationCalculatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    When I finalize the wages for the employee
    Then The pulsar WageCalculationFinalizedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The wage calculation contains the correct commute
    And The pulsar FinalizedWageCalculationAllocationDeltaCalculatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar PayslipCreatedPublicEvent event should contain data with reference ${result}[person][ssin]
    And The pulsar SettlementForPersonCreatedPublicEvent events should contain data for the person with reference ${result}[person][person_ess_reference]
    And The pulsar FinalizationResultCreatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar FiscalReliefCalculatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar EmployerSocialSecurityCalculationPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And I send all meeal vouchers
    And I check something has arrived in the FTP folder of meal-vouchers-edenred  filter_current_date=${True}
    And The amount of files is different

Verify that when there is a validation error for a structural agreement no Wagecalculation events are generated
    [Tags]  C_15674  ISAE  E2E  PublicEvents  Pulsar  Regression
    Given I create a company and an agreement for a structural employee
    When I set an incorrect bicycle allowance distance for the agreement
    And I wait for the wage calculation
    And The pulsar StructuralEmployeeAgreementValidatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar CompanyOnboardingApprovedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar event BicycleAllowancesValidatedPublicEvent is created for ${agreement_reference} checking on error DISTANCE
    And The pulsar ContractValidatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar ImposedGrossWageElementsValidatedPublicEvent events should contain data for the person with reference ${result}[person][person_ess_reference]
    And The pulsar BasicWagesValidatedPublicEvent events should contain data for the person with reference ${result}[person][person_ess_reference]
    And The pulsar PersonValidatedPublicEvent events should contain data for the person with reference ${result}[person][person_ess_reference]
    Then The pulsar WageCalculationCalculatedPublicEvent event should not contain data with reference ${wage_calculation_id}

Verify that when there is no validation error for a Managing director agreement all the required events are generated
    [Tags]  C_15673  E2E  ISAE  PublicEvents  Pulsar  Regression
    Given I create a company, an employee and an Managing Director contract for that employee
    And I check something has arrived in the FTP folder of meal-vouchers-edenred  ${False}
    And I store the amount of files
    And I add stock options to the contract for the amount of 1000
    And I add a cost allocation for the contract with 2 cost centres
    And The pulsar ManagingDirectorAgreementValidatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar CompanyOnboardingApprovedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar ContractValidatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar FinancialProductsValidatedPublicEvent event should contain data with reference ${result}[company][company_ess_reference]
    And The pulsar ImposedGrossWageElementsValidatedPublicEvent events should contain data for the person with reference ${result}[person][person_ess_reference]
    And The pulsar PersonValidatedPublicEvent events should contain data for the person with reference ${result}[person][person_ess_reference]
    And The pulsar WageCalculationCalculatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    When I finalize the wages for the employee
    Then The pulsar WageCalculationFinalizedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar RemunerationSlipCreatedPublicEvent events should contain data for the person with reference ${result}[person][person_ess_reference]
    And The pulsar FinalizedWageCalculationAllocationDeltaCalculatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar SettlementForPersonCreatedPublicEvent events should contain data for the person with reference ${result}[person][person_ess_reference]
    And The pulsar FinalizationResultCreatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar FiscalReliefCalculatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar EmployerSocialSecurityCalculationPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And I send all meeal vouchers
    And I check something has arrived in the FTP folder of meal-vouchers-edenred  filter_current_date=${True}
    And The amount of files is different

Verify that when there is an validation error for a Managing director agreement no Wagecalculation events are generated
    [Tags]  C_15675  E2E  ISAE  PublicEvents  Pulsar  Regression
    Given I create a company, an employee and an Managing Director contract for that employee
    When I set an invalid stock value definition for the agreement
    And I wait for the wage calculation
    And The pulsar ManagingDirectorAgreementValidatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar CompanyOnboardingApprovedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar event FinancialProductsValidatedPublicEvent is created for ${agreement_reference} checking on error STOCK_OPTION_VALUE
    And The pulsar ContractValidatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar ImposedGrossWageElementsValidatedPublicEvent events should contain data for the person with reference ${result}[person][person_ess_reference]
    And The pulsar PersonValidatedPublicEvent events should contain data for the person with reference ${result}[person][person_ess_reference]
    Then The pulsar WageCalculationCalculatedPublicEvent event should not contain data with reference ${wage_calculation_id}

Verify that when there is no validation error for a person with a flexi contract all the required events are generated
    [Tags]  C_15676  Flexi  E2E  ISAE  PublicEvents  Pulsar  Regression
    Given I create a company, an employee with a flexi agreement
    And I check something has arrived in the FTP folder of meal-vouchers-edenred  ${False}
    And I store the amount of files
    And I add bicycle allowance for 15 km
    And I add a cost allocation for the contract with 2 cost centres
    And The pulsar OccasionalEmployeeAgreementValidatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar CompanyOnboardingApprovedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar ContractValidatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar BicycleAllowancesValidatedPublicEvent event should contain data with reference ${result}[company][company_ess_reference]
    And The pulsar ImposedGrossWageElementsValidatedPublicEvent events should contain data for the person with reference ${result}[person][person_ess_reference]
    And The pulsar BasicWagesValidatedPublicEvent events should contain data for the person with reference ${result}[person][person_ess_reference]
    And The pulsar PersonValidatedPublicEvent events should contain data for the person with reference ${result}[person][person_ess_reference]
    And The pulsar WageCalculationCalculatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    When I finalize the wages for the employee
    Then The pulsar WageCalculationFinalizedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The wage calculation contains the correct commute
    And The pulsar FinalizedWageCalculationAllocationDeltaCalculatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar PayslipCreatedPublicEvent event should contain data with reference ${result}[person][ssin]
    And The pulsar SettlementForPersonCreatedPublicEvent events should contain data for the person with reference ${result}[person][person_ess_reference]
    And The pulsar FinalizationResultCreatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar FiscalReliefCalculatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar EmployerSocialSecurityCalculationPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And I send all meeal vouchers
    And I check something has arrived in the FTP folder of meal-vouchers-edenred  filter_current_date=${True}
    And The amount of files is different

Verify that when there is a validation error for a person with a flexi contract no Wagecalculation events are generated
    [Tags]  C_15677  Flexi  E2E  ISAE  PublicEvents  Pulsar  Regression
    Given I create a company, an employee with a flexi agreement
    When I set an incorrect bicycle allowance distance for the agreement
    And I wait for the wage calculation
    And The pulsar OccasionalEmployeeAgreementValidatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar CompanyOnboardingApprovedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar ContractValidatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar event BicycleAllowancesValidatedPublicEvent is created for ${agreement_reference} checking on error DISTANCE
    And The pulsar ImposedGrossWageElementsValidatedPublicEvent events should contain data for the person with reference ${result}[person][person_ess_reference]
    And The pulsar BasicWagesValidatedPublicEvent events should contain data for the person with reference ${result}[person][person_ess_reference]
    And The pulsar PersonValidatedPublicEvent events should contain data for the person with reference ${result}[person][person_ess_reference]
    Then The pulsar WageCalculationCalculatedPublicEvent event should not contain data with reference ${wage_calculation_id}

Verify that when there is no validation error for a person with an IBO contract all the required events are generated
    [Tags]  C_15678  IBO  E2E  ISAE  PublicEvents  Pulsar  Regression
    Given I create a company, an employee with an IBO agreement
    And I add bicycle allowance for 15 km
    And I add a cost allocation for the contract with 2 cost centres
    And The pulsar IndividualVocationalTrainingAgreementValidatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar CompanyOnboardingApprovedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar ContractValidatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar BicycleAllowancesValidatedPublicEvent event should contain data with reference ${result}[company][company_ess_reference]
    And The pulsar ImposedGrossWageElementsValidatedPublicEvent events should contain data for the person with reference ${result}[person][person_ess_reference]
    And The pulsar PersonValidatedPublicEvent events should contain data for the person with reference ${result}[person][person_ess_reference]
    And The pulsar WageCalculationCalculatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    When I finalize the wages for the employee
    Then The pulsar WageCalculationFinalizedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The wage calculation contains the correct commute
    And The pulsar FinalizedWageCalculationAllocationDeltaCalculatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar PayslipCreatedPublicEvent event should contain data with reference ${result}[person][ssin]
    And The pulsar SettlementForPersonCreatedPublicEvent events should contain data for the person with reference ${result}[person][person_ess_reference]
    And The pulsar FinalizationResultCreatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar FiscalReliefCalculatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar EmployerSocialSecurityCalculationPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]

Verify that when there is a validation error for a person with an IBO contract no Wagecalculation events are generated
    [Tags]  C_15679  IBO  E2E  ISAE  PublicEvents  Pulsar  Regression
    Given I create a company, an employee with an IBO agreement
    When I set an incorrect bicycle allowance distance for the agreement
    And I wait for the wage calculation
    And The pulsar IndividualVocationalTrainingAgreementValidatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar CompanyOnboardingApprovedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar ContractValidatedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The pulsar event BicycleAllowancesValidatedPublicEvent is created for ${agreement_reference} checking on error DISTANCE
    And The pulsar ImposedGrossWageElementsValidatedPublicEvent events should contain data for the person with reference ${result}[person][person_ess_reference]
    And The pulsar PersonValidatedPublicEvent events should contain data for the person with reference ${result}[person][person_ess_reference]
    Then The pulsar WageCalculationCalculatedPublicEvent event should not contain data with reference ${wage_calculation_id}

*** Keywords ***
I create a company and an agreement for a structural employee
    ${wage_validation_end_date}=  test_helpers.Get Date   month=1  day=31
    ${c}=    Create Base Setup  client=${client}  prefix=tst  wage_validation_end_date=${wage_validation_end_date}
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Set Test Variable    ${start_date}  ${c}[2]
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
    Set Test Variable  ${wage_period_end_date}   ${wage_validation_end_date}

I create a company, an employee and an Managing Director contract for that employee
    ${wage_validation_end_date}=  test_helpers.Get Date  month=1  day=31
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=mdtst
    ...    agreement_type=managing_director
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
    Set Test Variable  ${wage_period_end_date}  ${wage_validation_end_date}
    Set Test Variable  ${start_date}  ${start_date}

I create a company, an employee with a flexi agreement
    ${start_date}  test_helpers.Get Date  month=1  day=1
    ${end_date}    test_helpers.Get Date  month=3  day=31
    ${wage_period_end_date}=  test_helpers.Get Date  day=31  month=1
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=fltds  
    ...    start_date=${start_date}
    ...    end_date=${end_date}
    ...    wage_validation_end_date=${end_date}
    ...    company_end_date=${EMPTY}  is_flexi=True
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
    Should Not Be Empty  ${result}[person][person_id]
    Should Not Be Empty  ${result}[company][company_id]
    Should Not Be Empty  ${result}[agreement][agreement_id]
    Should Not Be Empty  ${result}[wage_validation][results]  msg=The wage validation results should not be empty
    Set Test Variable  ${wage_period_end_date}   ${wage_period_end_date}

I create a company, an employee with an IBO agreement
    ${start_date}  test_helpers.Get Date  month=1  day=1
    ${end_date}    test_helpers.Get Date  month=3  day=31
    ${wage_period_end_date}=  test_helpers.Get Date  day=31  month=1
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
    Set Test Variable  ${wage_period_end_date}   ${wage_period_end_date}

I add bicycle allowance for ${distance} km
    ${start_date}=  test_helpers.Get Date  month=1  day=1
    ${result}=  Add Bicycle Allowances  client=${client}  setup=${result}  start_date=${start_date}  distance=${distance}
    Should Be Equal As Integers  ${result.status}  204

I add a cost allocation for the contract with 2 cost centres
    ${cost_centre}=  Create Multiple Allocation   allocation_key=BlueColor   cost_center=A   fraction=0.8  cost_center1=B   fraction1=0.2
    ${r}=   Set Cost Allocation  client=${client}  setup=${result}   allocation=${cost_centre}
    Set Test Variable    ${allocation_result}   ${cost_centre}
    Should Be Equal As Integers  ${r.status}   204

The wage calculation contains the correct commute
    Log List  ${events}
    Capture Created Data    wage_calculation   ${events}[0]
    ${element}=  Find Object By Key Value  obj=${events}[0]  target_key=@type  target_value=TransportAllowanceWageConcept
    Log Dictionary  ${element}
    Capture Created Data    wage_calculation   ${element}

I set an incorrect bicycle allowance distance for the agreement
    ${r}=  Set Incorrect Bicycle Allowance Configuration For Agreement  client=${client}   setup=${result}
    Should Be Equal As Integers  ${r.status}   204

I set an invalid stock value definition for the agreement
    ${r}=  Set Incorrect Stock Value For Agreement  client=${client}   setup=${result}
    Should Be Equal As Integers   ${r}[status]   204

I add stock options to the contract for the amount of ${value}
    ${stock_date}=  test_helpers.Get Date  month=1  day=1
    ${r}=  Set Stock Options
    ...    client=${client}
    ...    setup=${result}
    ...    calculationDate=${stock_date}
    ...    value=${value}
    ...    taxWithholdingAtSource=55
    ...    valuatedPercentage=9
    Should Be Equal As Integers  ${r.status}   204

I send all meeal vouchers
    ${r}=  Send All Meal Vouchers  client=${client}

I store the amount of files
    Set Test Variable  ${before_test}  ${amount_of_files}

The amount of files is different
    Should Not Be Equal  ${before_test}  ${amount_of_files}