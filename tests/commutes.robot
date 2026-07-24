*** Settings ***
Documentation     Basic tests for wage calculation for different employee types.

Resource    tests/resources/pulsar.resource
Test Setup  Pulsar cleanup
Test Teardown  Close Pulsar Client  ${pulsar_client}

Library    resources/test_helpers.py
library    resources/test_helpers_wages.py
Library    resources/utils/json_helpers.py
Library    ExceptionTracebackListener.py   ${report_created}   ERROR

*** Variables ***
${result}
${report_created}
${factory}
${wage_result}
${wage_validation_end_date}
${events}

*** Test Cases ***
##  TODO: Private for PC200 min <3
Verify that the wage calculation is correct when I add commute type private
    [Documentation]    Verify that the wage calculation is correct when I add commute type private.
    [Tags]  C_10495  Commute  WageCalculation  WhiteCollar
    Given I have created a company, an employee and an agreement
    When I add commute type PRIVATE for 10 km with MONTH and DAILY_AMOUNT_IN_5_DAY_WEEK
    And I finalize the wages for the employee
    Then The pulsar WageCalculationFinalizedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The wage calculation contains the correct commute

Verify that the wage calculation is correct when I add commute type train
    [Documentation]    Verify that the wage calculation is correct when I add commute type train.
    [Tags]  C_10496  Commute  WageCalculation  WhiteCollar
    Given I have created a company, an employee and an agreement
    When I add commute type TRAIN for 10 km with MONTH and NO_CONVERSION
    And I finalize the wages for the employee
    Then The pulsar WageCalculationFinalizedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The wage calculation contains the correct commute

Verify that the wage calculation is correct when I add commute type public transport
    [Documentation]    Verify that the wage calculation is correct when I add commute type public transport.
    [Tags]  C_10497  Commute  WageCalculation  WhiteCollar
    Given I have created a company, an employee and an agreement
    When I add commute type PUBLIC_TRANSPORT_OTHER_THAN_TRAIN for 10 km with MONTH and NO_CONVERSION
    And I finalize the wages for the employee
    Then The pulsar WageCalculationFinalizedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The wage calculation contains the correct commute

Verify that the wage calculation is correct when I add commute type De lijn
    [Documentation]    Verify that the wage calculation is correct when I add commute type De lijn.
    [Tags]  C_10498  Commute  WageCalculation  WhiteCollar
    Given I have created a company, an employee and an agreement
    When I add commute type DE_LIJN for 10 km with MONTH and NO_CONVERSION
    And I finalize the wages for the employee
    Then The pulsar WageCalculationFinalizedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The wage calculation contains the correct commute

Verify that the wage calculation is correct when I add commute type MIVB
    [Documentation]    Verify that the wage calculation is correct when I add commute type MIVB.
    [Tags]  C_10499  Commute  WageCalculation  WhiteCollar
    Given I have created a company, an employee and an agreement
    When I add commute type MIVB for 10 km with MONTH and NO_CONVERSION
    And I finalize the wages for the employee
    Then The pulsar WageCalculationFinalizedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The wage calculation contains the correct commute

Verify that the wage calculation is correct when I add commute type Brupass
    [Documentation]    Verify that the wage calculation is correct when I add commute type BRUPASS.
    [Tags]  C_10500  Commute  WageCalculation  WhiteCollar
    Given I have created a company, an employee and an agreement
    When I add commute type BRUPASS for 10 km with MONTH and NO_CONVERSION
    And I finalize the wages for the employee
    Then The pulsar WageCalculationFinalizedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The wage calculation contains the correct commute

Verify that the wage calculation is correct when I add commute type Brupass XL
    [Documentation]    Verify that the wage calculation is correct when I add commute type Brupass XL.
    [Tags]  C_10501  Commute  WageCalculation  WhiteCollar
    Given I have created a company, an employee and an agreement
    When I add commute type BRUPASS_XL for 10 km with MONTH and NO_CONVERSION
    And I finalize the wages for the employee
    Then The pulsar WageCalculationFinalizedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The wage calculation contains the correct commute

Verify that the wage calculation is correct when I add bicycle-allowances
    [Documentation]   Verify that the wage calculation is correct when I add the bicycle-allowances
    [Tags]  C_10502  Commute  WageCalculation  WhiteCollar
    Given I have created a company, an employee and an agreement
    When I add bicycle allowance for 15 km
    And I finalize the wages for the employee
    Then The pulsar WageCalculationFinalizedPublicEvent events should contain data for the company with reference ${result}[company][company_ess_reference]
    And The wage calculation contains the correct commute

*** Keywords ***
I have created a company, an employee and an agreement
    ${wage_validation_end_date}=  Get Date  month=1  day=31
    ${c}=    Create Base Setup  client=${client}  prefix=tst  wage_validation_end_date=${wage_validation_end_date}
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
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
    Set Test Variable  ${wage_validation_end_date}   ${wage_validation_end_date}

I have created a company, an employee and a flexi agreement
    ${start_date}  Get Date  month=1  day=1
    ${end_date}    Get Date  month=3  day=31
    ${c}=   Create Base Setup  client=${client}  prefix=flxtst  
    ...    start_date=${start_date}  end_date=${end_date}
    ...    wage_validation_end_date=${end_date}  company_end_date=${EMPTY}  is_flexi=True
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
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

I add commute type ${commute_type} for ${distance} km with ${rate_type} and ${calculation_type}
    ${start_date}=  Get Date  month=1  day=1
    ${result}=  test_helpers.add_commute_to_agreement  client=${client}  setup=${result}  commute_type=${commute_type}
    ...    start_date=${start_date}   distance=${distance}  rate_type=${rate_type}   calculation_method=${calculation_type}
    Should Be Equal As Integers  ${result.status}  204

I add bicycle allowance for ${distance} km
    ${start_date}=  Get Date  month=1  day=1
    ${result}=  Add Bicycle Allowances  client=${client}  setup=${result}  start_date=${start_date}  distance=${distance}
    Should Be Equal As Integers  ${result.status}  204

I finalize the wages for the employee
    ${start_date}=  Get Date  month=1  day=31
    ${r}=  Complete Wage Calculation  factory=${factory}  setup=${result}  end_date=${wage_validation_end_date}  start_date=${start_date}
    Should Not Be Empty  ${r}   msg=Finalizing of the wage failed
    Log List  ${r}[periods_processed]
    Set Suite Variable  ${wage_result}  ${r}

The wage calculation contains the correct commute
    Log List  ${events}
    ${element}=  Find Object By Key Value  obj=${events}[0]  target_key=@type  target_value=TransportAllowanceWageConcept
    Log Dictionary  ${element}