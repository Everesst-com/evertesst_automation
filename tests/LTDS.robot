*** Settings ***
Documentation  These are the test around Fiscal
Resource       resources/wages.resource

Library  resources.test_helpers_ltds

*** Variables ***
${client}
${company_details}
${person_details}
*** Test Cases ***
Verify that when I create a basic WHITE_COLAR agreement the LTDS event is generated
    [Tags]  WhiteCollar   LTDS
    Given I create a company, an employee and a white collar contract
    When I finalize the wages for the employee
    And I search for the wage declarations for ${result}[company][company_ess_reference]
    Then I can get the details of the wage declaration
    And The data in the event is correct

Verify that when I create a basic Flexi agreement the LTDS event is generated
    [Tags]  Flexi  LTDS
    Given I create a company, an employee with a flexi agreement
    When I finalize the wages for the employee
    And I search for the wage declarations for ${result}[company][company_ess_reference]
    Then I can get the details of the wage declaration
    And The data in the event is correct

*** Keywords ***
I create a company, an employee and a white collar contract
    ${wage_period_end_date}=  Get Date  day=31  month=1
    ${c}=  Create Base Setup  
    ...    client=${client}
    ...    prefix=ltds
    ...    company_end_date=${EMPTY}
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
    Set Test Variable  ${start_date}  ${start_date}
    Set Test Variable  ${wage_period_end_date}   ${wage_period_end_date}
    Set Test Variable  ${company_details}   ${result}[company]
    Set Test Variable  ${person_details}  ${result}[person]

I create a company, an employee with a flexi agreement
    ${start_date}  Get Date  month=1  day=1
    ${end_date}    Get Date  month=3  day=31
    ${wage_period_end_date}=  Get Date  day=31  month=1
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
    Set Test Variable  ${company_details}   ${result}[company]
    Set Test Variable  ${person_details}  ${result}[person]

I search for the wage declarations for ${company_ess_ref}
    ${result}=  Get All Wage Declarations
    ...    client=${client}
    ...    company_ess_ref=${company_ess_ref}
    Log Dictionary  ${result}
    ${length}=  Get Length  ${result}[content]
    Should Not Be Equal As Integers   ${length}  0   msg="No wage declaration found in WGRS for company: ${company_ess_ref}"
    Set Test Variable  ${wage_result}   ${result}[content][0]

I can get the details of the wage declaration
    ${result}=   Get Wage Declaration Detail  client=${client}   wage_calulation_id=${wage_result}[id]
    Log Dictionary  ${result}
    ${length}=  Get Length  ${result}
    Should Be True  ${length}>0  msg=No details found
    Set Test Variable  ${event_result}  ${result}

The data in the event is correct
    Should Not Be Empty   ${event_result}[enterprise]  msg=The required part: enterprise is empty
    Should Be Equal       ${event_result}[enterprise][enterpriseNumber]   ${company_details}[company_number]
    Should Be Equal       ${event_result}[id]  ${wage_result}[id]
    Should Not Be Empty   ${event_result}[fiscalFeatures]  msg=The required part: fiscalFeatures is empty
    The fiscalFeatures in the event contains the required fields
    Should Not Be Empty   ${event_result}[identifyingSocialFeatures]  msg=The required part: identifyingSocialFeatures is empty
    The identifyingSocialFeatures in the event contains the required fields
    Should Not Be Empty   ${event_result}[naturalPerson]  msg=The required part: naturalPerson is empty
    Should Be Equal       ${event_result}[naturalPerson][ssin]  ${person_details}[ssin]
    Should Not Be Empty   ${event_result}[relation]  msg=The required part: relation is empty
    The mealvoucher data is present and correct
    The ecovoucher data is present and correct

The fiscalFeatures in the event contains the required fields
    Log List  ${event_result}[fiscalFeatures]
    Should Not Be Empty   ${event_result}[fiscalFeatures][0][startDate]
    Should Not Be Empty   ${event_result}[fiscalFeatures][0][endDate]
    ${find_key}=  Is Key Found  ${event_result}[fiscalFeatures][0]   target_key=civilStatusType
    Should Be True   ${find_key}
    ${find_key}=  Is Key Found  ${event_result}[fiscalFeatures][0]   target_key=numberOfDependentChildren
    Should Be True   ${find_key}
    ${find_key}=  Is Key Found  ${event_result}[fiscalFeatures][0]   target_key=numberOfDependentDisabledChildren
    Should Be True   ${find_key}
    ${find_key}=  Is Key Found  ${event_result}[fiscalFeatures][0]   target_key=numberOfDependents
    Should Be True   ${find_key}
    ${find_key}=  Is Key Found  ${event_result}[fiscalFeatures][0]   target_key=numberOfDisabledDependents
    Should Be True   ${find_key}
    ${find_key}=  Is Key Found  ${event_result}[fiscalFeatures][0]   target_key=disabilityIndicator
    Should Be True   ${find_key}
    ${find_key}=  Is Key Found  ${event_result}[fiscalFeatures][0]   target_key=crossBorderWorker
    Should Be True   ${find_key}
    ${find_key}=  Is Key Found  ${event_result}[fiscalFeatures][0]   target_key=belgianResident
    Should Be True   ${find_key}
    ${find_key}=  Is Key Found  ${event_result}[fiscalFeatures][0]   target_key=numberOfDependentsNeedingCare
    Should Be True   ${find_key}
    ${find_key}=  Is Key Found  ${event_result}[fiscalFeatures][0]   target_key=retired
    Should Be True   ${find_key}

The identifyingSocialFeatures in the event contains the required fields
    Log List  ${event_result}[identifyingSocialFeatures]
    Should Not Be Empty   ${event_result}[identifyingSocialFeatures][0][startDate]
    Should Not Be Empty   ${event_result}[identifyingSocialFeatures][0][endDate]
    Should Not Be Empty   ${event_result}[identifyingSocialFeatures][0][employerClass]
    Should Not Be Empty   ${event_result}[identifyingSocialFeatures][0][workerCode]
    Should Not Be Empty   ${event_result}[identifyingSocialFeatures][0][operationalSocialFeatures]

The mealvoucher data is present and correct
    Log List  ${event_result}[identifyingSocialFeatures][0][operationalSocialFeatures][0][financialElements]
    ${meal_voucher}=  Find Object By Key Value   ${event_result}[identifyingSocialFeatures][0][operationalSocialFeatures][0][financialElements]   target_key=code   target_value=0070001
    Should Not Be Empty  ${meal_voucher}  msg="The finicial element for meal voucher is not found"
    Log Dictionary  ${meal_voucher}

The ecovoucher data is present and correct
    Log List  ${event_result}[identifyingSocialFeatures][0][operationalSocialFeatures][0][financialElements]
    ${meal_voucher}=  Find Object By Key Value   ${event_result}[identifyingSocialFeatures][0][operationalSocialFeatures][0][financialElements]   target_key=code   target_value=0070002
    Should Not Be Empty  ${meal_voucher}  msg="The finicial element for eco voucher is not found"
    Log Dictionary  ${meal_voucher}