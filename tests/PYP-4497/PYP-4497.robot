*** Settings ***
Documentation    PYP-4497
Resource    resources/wages.resource
Resource    resources/pulsar.resource
Test Setup  Pulsar cleanup
Test Teardown  Close Pulsar Client  ${pulsar_client}


*** Variables ***
${client}
${pulsar_client}
${factory}
${result}
${start_date}
${wage_period_end_date}

*** Test Cases ***
Verify that WageCalculationFinalizedPublicEvent has correct properties added and renamed
    [Tags]  C_16504  PYP-4497  PublicEvents  WhiteCollar  ISO-8601  Pulsar
    Given I have an agreement with a company car that started last month
    When I finalize the wages for the employee
    Then One wage period is finalized
    And The pulsar WageCalculationFinalizedPublicEvent event should contain data with reference ${result}[company][company_ess_reference]
    And The WageCalculationFinalizedPublicEvent payload should contain the fields companyId, companyEssReference, companyCarEssReference, wageFinalizationId

Verify that WageCalculationCalculatedPublicEvent has correct timestamp format ISO-8601
    [Tags]  C_16505  PYP-4497  WhiteCollar  PublicEvents  ISO-8601  Pulsar
    Given I have an agreement with a company car that started last month
    When I finalize the wages for the employee
    Then One wage period is finalized
    And The pulsar WageCalculationCalculatedPublicEvent event should contain data with reference ${result}[company][company_ess_reference]
    And The WageCalculationCalculatedPublicEvent payload field wageCalculationTimestamp should be in ISO-8601 notation

Verify that FinalizationResultCreatedPublicEvent has correct properties added and renamed
    [Tags]  C_16506  PYP-4497  PublicEvents  WhiteCollar  Pulsar
    Given I have an agreement with a company car that started last month
    When I finalize the wages for the employee
    Then The pulsar FinalizationResultCreatedPublicEvent event should contain data with reference ${result}[company][company_ess_reference]
    And The FinalizationResultCreatedPublicEvent payload should contain the field wageFinalizationId


Verify that PayslipCreatedPublicEvent has correct timestamp format ISO-8601
    [Tags]  C_16507  PYP-4497  WhiteCollar  PublicEvents  ISO-8601  Pulsar
    Given I have an agreement with a company car that started last month
    When I finalize the wages for the employee
    Then The pulsar PayslipCreatedPublicEvent event should contain data with reference ${result}[person][ssin]
    And The PayslipCreatedPublicEvent payload field creationTimestamp should be in ISO-8601 notation
    And The PayslipCreatedPublicEvent payload field wageFinalizationTimestamp should be in ISO-8601 notation

Verify that WageCalculationFinalizedPublicEvent has correct timestamp format ISO-8601
    [Tags]  C_16508  PYP-4497  WhiteCollar  PublicEvents  ISO-8601  Pulsar
    Given I have an agreement with a company car that started last month
    When I finalize the wages for the employee
    Then One wage period is finalized
    And The pulsar WageCalculationFinalizedPublicEvent event should contain data with reference ${result}[company][company_ess_reference]
    And The WageCalculationFinalizedPublicEvent payload field wageCalculationTimestamp should be in ISO-8601 notation
    And The WageCalculationFinalizedPublicEvent payload field wageFinalizationTimestamp should be in ISO-8601 notation

Verify that VacationBalanceCalculatedForEmployeePublicEvent has correct properties added and renamed
    [Tags]  C_16509  PYP-4497  Vacationbalance  WhiteCollar  Pulsar  PublicEvents
    Given I have a structural agreement with an end date
    When I finalize the wages for the employee
    Then All periods until the agreement end date are finalized
    And The pulsar VacationBalanceCalculatedForEmployeePublicEvent event should contain data with reference ${result}[company][company_ess_reference]
    And The VacationBalanceCalculatedForEmployeePublicEvent payload should contain the fields companyId, companyEssReference, personEssReference, agreementEssReference, agreementId, personId
    And The VacationBalanceCalculatedForEmployeePublicEvent payload should not contain the field essAgreementReference


Verify that VacationCertificatePreviousServiceYearCreatedPublicEvent have correct properties added and renamed
    [Tags]  C_16510  PYP-4497  VacationCertificate  WhiteCollar  ISO-8601  PublicEvents  Pulsar
    Given I have a structural agreement that started in the previous year
    When I finalize the wages for the employee
    Then The pulsar VacationCertificatePreviousServiceYearCreatedPublicEvent event should contain data with reference ${result}[person][ssin]
    And The VacationCertificatePreviousServiceYearCreatedPublicEvent payload should contain the fields companyId, personId, agreementId, personEssReference , companyEssReference , agreementEssReference
    And The VacationCertificatePreviousServiceYearCreatedPublicEvent payload should not contain the field essAgreementReference
    And The VacationCertificatePreviousServiceYearCreatedPublicEvent payload field finalizationDateTime should be in ISO-8601 notation
    And The VacationCertificatePreviousServiceYearCreatedPublicEvent payload field creationDateTime should be in ISO-8601 notation

Verify that VacationCertificateCurrentServiceYearCreatedPublicEvent have correct properties added and renamed
    [Tags]  C_16542  PYP-4497  VacationCertificate  WhiteCollar  ISO-8601  Pulsar  PublicEvents
    Given I have a structural agreement that started in the previous year
    When I finalize the wages for the employee
    Then The pulsar VacationCertificateCurrentServiceYearCreatedPublicEvent event should contain data with reference ${result}[person][ssin]
    And The VacationCertificateCurrentServiceYearCreatedPublicEvent payload should contain the fields companyId, personId, agreementId, personEssReference , companyEssReference , agreementEssReference
    And The VacationCertificateCurrentServiceYearCreatedPublicEvent payload field finalizationDateTime should be in ISO-8601 notation
    And The VacationCertificateCurrentServiceYearCreatedPublicEvent payload field creationDateTime should be in ISO-8601 notation


*** Keywords ***
I have an agreement with a company car that started last month
    ${start_date}=  test_helpers.Get Date  months=-1  day=1
    ${wage_period_end_date}=  test_helpers.Get Date  months=-1  day=31
    ${random_car_reference}=  test_helpers.Random Car Reference
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=pyp4497
    ...    start_date=${start_date}
    ...    wage_validation_end_date=${wage_period_end_date}
    ...    with_company_car=True
    ...    company_car_ess_reference=${random_car_reference}
    ...    fuel_type=ELECTRIC
    Set Test Variable    ${factory}   ${c}[0]
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${start_date}   ${start_date}
    Set Test Variable    ${wage_period_end_date}   ${wage_period_end_date}
    Should Not Be Empty  ${result}[wage_validation][results][0]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]

One wage period is finalized
    ${periods}=  Get Length  ${wage_result}[periods_processed]
    Should Be Equal As Integers  ${periods}  1  msg=Expected 1 finalized period up to ${wage_period_end_date}

I have a structural agreement with an end date
    ${start_date}=  test_helpers.Get Date  months=-3  day=1
    ${agreement_end_date}=  test_helpers.Get Date  months=-1  day=31
    I have a structural agreement from ${start_date} until ${agreement_end_date}

I have a structural agreement that started in the previous year
    # ponytail: ends on 31 January of this year, so in January that end date is still in the future
    ${start_date}=  test_helpers.Get Date  years=-1  month=12  day=1
    ${agreement_end_date}=  test_helpers.Get Date  month=1  day=31
    I have a structural agreement from ${start_date} until ${agreement_end_date}

I have a structural agreement from ${start_date} until ${agreement_end_date}
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=pyp4497
    ...    start_date=${start_date}
    ...    agreement_end_date=${agreement_end_date}
    ...    wage_validation_end_date=${agreement_end_date}
    Set Test Variable    ${factory}   ${c}[0]
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${start_date}   ${start_date}
    Set Test Variable    ${wage_period_end_date}   ${agreement_end_date}
    Log Dictionary  ${result}[agreement]
    Should Not Be Empty  ${result}[wage_validation][results][0]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]

All periods until the agreement end date are finalized
    ${periods}=  Get Length  ${wage_result}[periods_processed]
    ${expected}=  Evaluate  (int($wage_period_end_date[:4]) - int($start_date[:4])) * 12 + int($wage_period_end_date[5:7]) - int($start_date[5:7]) + 1
    Should Be Equal As Integers  ${periods}  ${expected}  msg=Expected ${expected} finalized periods from ${start_date} up to ${wage_period_end_date}
