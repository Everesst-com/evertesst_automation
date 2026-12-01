*** Settings ***
Documentation     Tests for Payment Slip.
Resource   tests/resources/pulsar.resource
Resource   tests/resources/wages.resource

Test Setup  Pulsar cleanup
Test Teardown  Close Pulsar Client  ${pulsar_client}

Library    libraries/wage-document.py

*** Variables ***
${report_created}
${result}
${factory}
${start_date}
${wage_result}
${wage_validation_end_date}
${events}
${reimbursement_code}

*** test cases ***
Verify that the payment slip is generated for a WITE COLLAR employee
    [Documentation]    Verify that the payment slip is generated with for a WHITE COLLAR employee.
    [Tags]  C_6130   PaymentSlip   WhiteCollar  Pulsar  PYP-5058
    Given I have created a company, an employee and a agreement
    When I finalize the wages for the employee
    Then The pulsar PayslipCreatedPublicEvent event should contain data with reference ${result}[person][ssin]
    And The payment slip contains the correct code 100
    And The payment slip contains the correct code 591
    And The payment slip contains the correct code 691
    And The PayslipCreatedPublicEvent payload should contain the fields agreementId, personId, companyId, wageFinalizationId
    And The PayslipCreatedPublicEvent payload should not contain the field subtotals, grossInCash, grossInKind, grossTotal
    And The PayslipCreatedPublicEvent payload field creationDateTime should be in ISO-8601 notation

Verify that the payment slip contains the otherTransportCommutingExemption
    [Documentation]    Verify that the payment slip is generated otherTransportCommutingExemption.
    [Tags]  C_7813  PaymentSlip  otherTransportCommutingExemption  Pulsar  PYP-5058
    Given I have created a company, an employee and a agreement
    When I add the commute of the OtherTransport
    And I finalize the wages for the employee
    Then The pulsar PayslipCreatedPublicEvent event should contain data with reference ${result}[person][ssin]
    And The payment slip contains the otherTransportCommutingExemption
    And The PayslipCreatedPublicEvent payload should contain the fields agreementId, personId, companyId, wageFinalizationId
    And The PayslipCreatedPublicEvent payload should not contain the field subtotals, grossInCash, grossInKind, grossTotal
    And The PayslipCreatedPublicEvent payload field creationDateTime should be in ISO-8601 notation
Verify that the payment slip contains the correct Reimbursement
    [Documentation]    Verify that the payment slip contains the correct reimbursement.
    [Tags]  C_8668  PaymentSlip  Reimbursement  Pulsar  PYP-5058
    Given I have created a company, an employee and a agreement
    When I add the reimbursement with code 510 and amount 10
    And I finalize the wages for the employee
    Then The pulsar PayslipCreatedPublicEvent event should contain data with reference ${result}[person][ssin]
    And The payment slip contains the correct code ${reimbursement_code}
    And The PayslipCreatedPublicEvent payload should contain the fields agreementId, personId, companyId, wageFinalizationId
    And The PayslipCreatedPublicEvent payload should not contain the field subtotals, grossInCash, grossInKind, grossTotal
    And The PayslipCreatedPublicEvent payload field creationDateTime should be in ISO-8601 notation

Verify that the payment slip is generated for a BLUE COLLAR employee
    [Documentation]    Verify that the payment slip is generated for a BLUE COLLAR employee.
    [Tags]  C_6131   PaymentSlip   BlueCollar  Pulsar  PYP-5058
    Given I have created a company, an employee and an agreement for a blue collar employee
    When I finalize the wages for the employee
    Then The pulsar PayslipCreatedPublicEvent event should contain data with reference ${result}[person][ssin]
    And The payment slip contains the correct code 100
    And The payment slip contains the correct code 591
    And The payment slip contains the correct code 691
    And The PayslipCreatedPublicEvent payload should contain the fields agreementId, personId, companyId, wageFinalizationId
    And The PayslipCreatedPublicEvent payload should not contain the field subtotals, grossInCash, grossInKind, grossTotal
    And The PayslipCreatedPublicEvent payload field creationDateTime should be in ISO-8601 notation

Verify that the payment slip is generated for an employee with a company car
    [Documentation]    Verify that the payment slip is generated for an employee with a company car.
    [Tags]  C_6132   PaymentSlip   WhiteCollar  CompanyCar  Pulsar  PYP-5058
    Given I have created a company, an employee and an agreement with a company car for that employee
    When I finalize the wages for the employee
    Then The pulsar PayslipCreatedPublicEvent event should contain data with reference ${result}[person][ssin]
    And The payment slip contains the correct code 100
    And The payment slip contains the correct code 591
    And The payment slip contains the correct code 691
    And The payment slip contains the correct code 381
    And The PayslipCreatedPublicEvent payload should contain the fields agreementId, personId, companyId, wageFinalizationId
    And The PayslipCreatedPublicEvent payload should not contain the field subtotals, grossInCash, grossInKind, grossTotal
    And The PayslipCreatedPublicEvent payload field creationDateTime should be in ISO-8601 notation

Verify that the payment slip is generated for a FLEXI employee
    [Documentation]  Verify that the payment slip is generated for a FLEXI employee
    [Tags]  C_8353   PaymentSlip  Flexi  Pulsar  PYP-5058
    Given I have created a company, an employee and a FLEXI agreement
    When I finalize the wages for the employee
    Then The pulsar PayslipCreatedPublicEvent event should contain data with reference ${result}[person][ssin]
    And The payment slip contains the correct code 100
    And The PayslipCreatedPublicEvent payload should contain the fields agreementId, personId, companyId, wageFinalizationId
    And The PayslipCreatedPublicEvent payload should not contain the field subtotals, grossInCash, grossInKind, grossTotal
    And The PayslipCreatedPublicEvent payload field creationDateTime should be in ISO-8601 notation

Verify that the payment slip contains the correct reimbursement for a FLEXI employee
    [Documentation]  Verify that the payment slip contains the correct reimbursement for a FLEXI employee
    [Tags]  C_8670   PaymentSlip  Flexi  Reimbursement  Pulsar  PYP-5058
    Given I have created a company, an employee and a FLEXI agreement
    When I add the reimbursement with code 510 and amount 10
    And I finalize the wages for the employee
    Then The pulsar PayslipCreatedPublicEvent event should contain data with reference ${result}[person][ssin]
    And The payment slip contains the correct code ${reimbursement_code}
    And The PayslipCreatedPublicEvent payload should contain the fields agreementId, personId, companyId, wageFinalizationId
    And The PayslipCreatedPublicEvent payload should not contain the field subtotals, grossInCash, grossInKind, grossTotal
    And The PayslipCreatedPublicEvent payload field creationDateTime should be in ISO-8601 notation

Verify that the payment slip event is generated for a person with a IBO contract
    [Documentation]  This test will check if a person has a IBO contract the payment slip is created
    [Tags]  C_14875   IBO  Pulsar  PaymentSlip  PYP-5058
    Given I have created a company and an employee with an IBO agreement
    When I finalize the wages for the employee
    Then The pulsar PayslipCreatedPublicEvent event should contain data with reference ${result}[person][ssin]
    And The payment slip contains the correct code 3295
    And The PayslipCreatedPublicEvent payload should contain the fields agreementId, personId, companyId, wageFinalizationId
    And The PayslipCreatedPublicEvent payload should not contain the field subtotals, grossInCash, grossInKind, grossTotal
    And The PayslipCreatedPublicEvent payload field creationDateTime should be in ISO-8601 notation

*** Keywords ***
I have created a company, an employee and a agreement
    ${start_date}=  Get Date  year=2024   month=1   day=1
    ${end_date}=  Get Date  year=2025   month=4  day=4  
    ${wage_validation_end_date}=  Get Date  year=2024   month=1  day=31
    ${c}=  Create Base Setup   client=${client}   prefix=evt  start_date=${start_date}
    ...    end_date=${end_date}   wage_validation_end_date=${wage_validation_end_date}  company_end_date=${EMPTY}
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty
    Set Test Variable  ${wage_period_end_date}  ${wage_validation_end_date}
    Set Test Variable  ${start_date}  ${start_date}

I have created a company, an employee and an agreement for a blue collar employee
    ${start_date}=  Get Date  year=2024   month=1   day=1
    ${end_date}=  Get Date  year=2025   month=4  day=4  
    ${wage_validation_end_date}=  Get Date  year=2024   month=1  day=31
    ${c}=  Create Base Setup   client=${client}   prefix=bcevt  start_date=${start_date}  nature_of_work=BLUE_COLLAR
    ...    end_date=${end_date}   wage_validation_end_date=${wage_validation_end_date}  company_end_date=${EMPTY}
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty
    Set Test Variable  ${wage_period_end_date}  ${wage_validation_end_date}
    Set Test Variable  ${start_date}  ${start_date}

I have created a company, an employee and an agreement with a company car for that employee
    ${random_car_reference}=    Random Car Reference
    ${start_date}=  Get Date  year=2024   month=1   day=1
    ${end_date}=  Get Date  year=2025   month=4  day=4  
    ${wage_validation_end_date}=  Get Date  year=2024   month=1  day=31
    ${c}=  Create Base Setup   client=${client}   prefix=ccevt  start_date=${start_date}  with_company_car=True  company_car_ess_reference=${random_car_reference}  
    ...    fuel_type=ELECTRIC  end_date=${end_date}   wage_validation_end_date=${wage_validation_end_date}  company_end_date=${EMPTY}
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty
    Set Test Variable  ${wage_period_end_date}  ${wage_validation_end_date}
    Set Test Variable  ${start_date}  ${start_date}

I have created a company, an employee and a FLEXI agreement
    ${start_date}  Get Date  month=7  day=1
    ${end_date}    Get Date  month=7  day=31
    ${c}=   Create Base Setup  client=${client}  prefix=fltst  
    ...    start_date=${start_date}  end_date=${end_date}  
    ...    wage_validation_end_date=${end_date}  company_end_date=${EMPTY}  is_flexi=True
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty
    Set Test Variable  ${wage_period_end_date}  ${end_date}
    Set Test Variable  ${start_date}  ${start_date}

I have created a company and an employee with an IBO agreement
    ${start_date}  Get Date  month=1  day=1
    ${end_date}    Get Date  month=3  day=31
    ${wage_validation_end_date}=  Get Date  month=1  day=31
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
    Set Test Variable  ${wage_period_end_date}  ${wage_validation_end_date}
    Set Test Variable  ${start_date}  ${start_date}

I add the commute of the OtherTransport
    ${result}=  Add Commute To Contract  client=${client}  setup=${result}  commute=PRIVATE  start_date=${start_date}
    Should Be Equal As Integers  ${result.status}  204

I add the reimbursement with code ${code} and amount ${amount}
    ${reimbursement_result}=    Create Reimbursement for agreement
    ...    client=${client}
    ...    setup=${result}
    ...    reimbursement_code=${code}    amount=${amount}  start_date=${start_date}   end_date=${None}
    Should Not Be Empty   ${reimbursement_result}  msg=Failed to create reimbursement with code ${code} for the agreement
    Set Test Variable  ${reimbursement_code}  ${code}

The payment slip contains the ${commute}
    FOR    ${event}    IN    @{events}
        Log Dictionary  ${event}
        ${result}=  Find Object By Key  obj=${event}  target_key=${commute}
        Should Not Be Empty  ${result}  msg="The ${commute} can not be found in the public event"
    END
    
The payment slip contains the correct code ${code}
    FOR    ${event}    IN    @{events}
        Log Dictionary  ${event}
        ${length}=    Get Length   ${code}
        IF   ${length} == 3
            ${code}=    Set Variable    0${code}
        END

        ${result}=  Find In Dictionary  dictionary=${event}  searchString=${code}
        ${length}=  Get Length  ${result}
        Should Be True   ${length} > 0  msg="The code ${code} can not be found in the public event"
    END
    