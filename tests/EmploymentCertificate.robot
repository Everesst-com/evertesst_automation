*** Settings ***
Documentation    Employment certificate for a structural agreement with an end date
Resource    resources/wages.resource
Resource    tests/resources/pulsar.resource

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
Finalize a structural agreement with an end date until the end of the period
    [Tags]  C_TODO  WIP  PYP-4497  EmploymentCertificate  WhiteCollar  Regression  ISO-8601
    Given I have a structural agreement with an end date
    When I finalize the wages for the employee
    Then All periods until the agreement end date are finalized
    And The pulsar EmploymentCertificateCreatedPublicEvent event should contain data with reference ${result}[person][ssin]
    And The EmploymentCertificateCreatedPublicEvent payload should contain the fields personId, companyId, agreementId, personEssReference, agreementEssReference, companyEssReference
    And The EmploymentCertificateCreatedPublicEvent payload should not contain the field essReference 
    And The EmploymentCertificateCreatedPublicEvent payload field creationDateTime should be in ISO-8601 notation


*** Keywords ***
I have a structural agreement with an end date
    ${start_date}=  test_helpers.Get Date  months=-3  day=1
    ${agreement_end_date}=  test_helpers.Get Date  months=-1  day=31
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
    Should Be Equal As Integers  ${periods}  3  msg=Expected 3 finalized periods up to ${wage_period_end_date}

The employment certificate contains the agreement period
    ${employment}=  Set Variable  ${events}[0][payload][employmentInformation]
    Log Dictionary  ${employment}
    Should Be Equal  ${employment}[essReference]  ${result}[agreement][agreement_ess_reference]
    Should Be Equal  ${employment}[startDate]  ${start_date}
    Should Be Equal  ${employment}[endDate]  ${wage_period_end_date}  msg=Certificate end date should be the agreement end date
    Should Be Equal  ${employment}[natureOfWork]  WHITE_COLLAR
