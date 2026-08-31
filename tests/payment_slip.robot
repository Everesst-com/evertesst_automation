*** Settings ***
Documentation     Tests for Payment Slip.
Resource   tests/resources/pulsar.resource

Test Setup  Pulsar cleanup
Test Teardown  Close Pulsar Client  ${pulsar_client}

Library    resources/test_helpers.py
Library    resources/test_helpers_wages.py
Library    resources/utils/json_helpers.py
Library    libraries/wage-document.py
Library    ExceptionTracebackListener.py   ${report_created}   ERROR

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
    [Tags]  C_6130   PaymentSlip   WhiteCollar  Pulsar
    Given I have created a company, an employee and a agreement
    When I finalize the wages for the employee
    Then The pulsar payment slip event should be generated for the employee
    And The payment slip contains the correct code 100
    And The payment slip contains the correct code 591
    And The payment slip contains the correct code 691

Verify that the payment slip contains the otherTransportCommutingExemption
    [Documentation]    Verify that the payment slip is generated otherTransportCommutingExemption.
    [Tags]  C_7813  PaymentSlip  otherTransportCommutingExemption  Pulsar
    Given I have created a company, an employee and a agreement
    When I add the commute of the OtherTransport
    And I finalize the wages for the employee
    Then The pulsar payment slip event should be generated for the employee
    And The payment slip contains the otherTransportCommutingExemption

Verify that the payment slip contains the correct Reimbursement
    [Documentation]    Verify that the payment slip contains the correct reimbursement.
    [Tags]  C_8668  PaymentSlip  Reimbursement  Pulsar
    Given I have created a company, an employee and a agreement
    When I add the reimbursement with code 510 and amount 10
    And I finalize the wages for the employee
    Then The pulsar payment slip event should be generated for the employee
    And The payment slip contains the correct code ${reimbursement_code}

Verify that the payment slip is generated for a BLUE COLLAR employee
    [Documentation]    Verify that the payment slip is generated for a BLUE COLLAR employee.
    [Tags]  C_6131   PaymentSlip   BlueCollar  Pulsar
    Given I have created a company, an employee and an agreement for a blue collar employee
    When I finalize the wages for the employee
    Then The pulsar payment slip event should be generated for the employee
    And The payment slip contains the correct code 100
    And The payment slip contains the correct code 591
    And The payment slip contains the correct code 691

Verify that the payment slip is generated for an employee with a company car
    [Documentation]    Verify that the payment slip is generated for an employee with a company car.
    [Tags]  C_6132   PaymentSlip   WhiteCollar  CompanyCar  Pulsar
    Given I have created a company, an employee and an agreement with a company car for that employee
    When I finalize the wages for the employee
    Then The pulsar payment slip event should be generated for the employee
    And The payment slip contains the correct code 100
    And The payment slip contains the correct code 591
    And The payment slip contains the correct code 691
    And The payment slip contains the correct code 381

Verify that the payment slip is generated for a FLEXI employee
    [Documentation]  Verify that the payment slip is generated for a FLEXI employee
    [Tags]  C_8353   PaymentSlip  Flexi  Pulsar
    Given I have created a company, an employee and a FLEXI agreement
    When I finalize the wages for the employee
    Then The pulsar payment slip event should be generated for the employee
    And The payment slip contains the correct code 100

Verify that the payment slip contains the correct reimbursement for a FLEXI employee
    [Documentation]  Verify that the payment slip contains the correct reimbursement for a FLEXI employee
    [Tags]  C_8670   PaymentSlip  Flexi  Reimbursement  Pulsar
    Given I have created a company, an employee and a FLEXI agreement
    When I add the reimbursement with code 510 and amount 10
    And I finalize the wages for the employee
    Then The pulsar payment slip event should be generated for the employee
    And The payment slip contains the correct code ${reimbursement_code}

*** Keywords ***
Pulsar cleanup
    ${pulsar_client}=  Open Pulsar Client  allow_log=True
    Clean up  env=${ENV}  pulsar_client=${pulsar_client}
    ${pulsar_client}=  Open Pulsar Client
    Set Suite Variable  ${pulsar_client}  ${pulsar_client}

I have created a company, an employee and a agreement
    ${start_date}=  Get Date  year=2024   month=1   day=1
    ${end_date}=  Get Date  year=2025   month=4  day=4  
    ${wage_validation_end_date}=  Get Date  year=2024   month=4  day=30
    ${c}=  Create Base Setup   client=${client}   prefix=evt  start_date=${start_date}
    ...    end_date=${end_date}   wage_validation_end_date=${wage_validation_end_date}  company_end_date=${EMPTY}
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty
    Set Suite Variable  ${wage_validation_end_date}  ${wage_validation_end_date}
    Set Suite Variable  ${start_date}  ${start_date}

I have created a company, an employee and an agreement for a blue collar employee
    ${start_date}=  Get Date  year=2024   month=1   day=1
    ${end_date}=  Get Date  year=2025   month=4  day=4  
    ${wage_validation_end_date}=  Get Date  year=2024   month=4  day=30
    ${c}=  Create Base Setup   client=${client}   prefix=bcevt  start_date=${start_date}  nature_of_work=BLUE_COLLAR
    ...    end_date=${end_date}   wage_validation_end_date=${wage_validation_end_date}  company_end_date=${EMPTY}
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty
    Set Suite Variable  ${wage_validation_end_date}  ${wage_validation_end_date}
    Set Suite Variable  ${start_date}  ${start_date}

I have created a company, an employee and an agreement with a company car for that employee
    ${random_car_reference}=    Random Car Reference
    ${start_date}=  Get Date  year=2024   month=1   day=1
    ${end_date}=  Get Date  year=2025   month=4  day=4  
    ${wage_validation_end_date}=  Get Date  year=2024   month=4  day=30
    ${c}=  Create Base Setup   client=${client}   prefix=ccevt  start_date=${start_date}  with_company_car=True  company_car_ess_reference=${random_car_reference}  
    ...    fuel_type=ELECTRIC  end_date=${end_date}   wage_validation_end_date=${wage_validation_end_date}  company_end_date=${EMPTY}
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty
    Set Suite Variable  ${wage_validation_end_date}  ${wage_validation_end_date}
    Set Suite Variable  ${start_date}  ${start_date}

I have created a company, an employee and a FLEXI agreement
    ${start_date}  Get Date  month=7  day=1
    ${end_date}    Get Date  month=7  day=31
    ${c}=   Create Base Setup  client=${client}  prefix=fltst  
    ...    start_date=${start_date}  end_date=${end_date}  
    ...    wage_validation_end_date=${end_date}  company_end_date=${EMPTY}  is_flexi=True
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty
    Set Suite Variable  ${wage_validation_end_date}  ${end_date}
    Set Suite Variable  ${start_date}  ${start_date}

I add the commute of the OtherTransport
    ${result}=  Add Commute To Contract  client=${client}  setup=${result}  commute=PRIVATE  start_date=${start_date}
    Should Be Equal As Integers  ${result.status}  204

I add the reimbursement with code ${code} and amount ${amount}
    ${reimbursement_result}=    Create Reimbursement for agreement
    ...    client=${client}
    ...    setup=${result}
    ...    reimbursement_code=${code}    amount=${amount}  start_date=${start_date}   end_date=${None}
    Should Not Be Empty   ${reimbursement_result}  msg=Failed to create reimbursement with code ${code} for the agreement
    Set Suite Variable  ${reimbursement_code}  ${code}

I finalize the wages for the employee
    ${r}=  Complete Wage Calculation  factory=${factory}  setup=${result}  end_date=${wage_validation_end_date}  start_date=${start_date}
    Should Not Be Empty  ${r}   msg=Finalizing of the wage failed
    Log List  ${r}[periods_processed]
    Set Suite Variable  ${wage_result}  ${r}

The payment slip should be generated for the employee
    ${events}=  Get Public Event For Reference  client=${client}
    ...    event_name=payslip  reference=${result}[person][ssin]
    Should Not Be Empty  ${events}  msg=The public event for the payment slip should be generated
    FOR    ${event}    IN    @{events}
        Log Dictionary  ${event}[calendar]
        Log Dictionary  ${event}[companyInformation]
        Log Dictionary  ${event}[employmentInformation]
        Log Dictionary  ${event}[paymentInformation]
        Log Dictionary  ${event}[personInformation]
    END
    
The pulsar payment slip event should be generated for the employee
    ${pulsar_events}=  Pulsar Event Reader For Ess Ref
    ...    pulsar_client=${pulsar_client}
    ...    env=${ENV}
    ...    event_name=PayslipCreatedPublicEvent
    ...    ess_reference=${result}[person][ssin]
    ...    timeout_milliseconds=800
    ...    break_on_first_occurrence=${True}
    ${length}=  Get Length  ${pulsar_events}
    Should Be True   ${length} > 0  msg=f"No public event found for person ssin: ${result}[person][ssin]"
    Log List  ${pulsar_events}
    Set Suite Variable  ${events}  ${pulsar_events}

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
        Should Be True   ${length} > 0  msg="The reimbursement with code ${code} can not be found in the public event"
    END
    