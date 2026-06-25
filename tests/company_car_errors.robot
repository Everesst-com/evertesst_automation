*** Settings ***
Documentation     Test for the error functionality regarding company cars.
Test Setup  Pulsar cleanup
Test Teardown  Close Pulsar Client  ${pulsar_client}


Library    resources/test_helpers_todos.py
Library    resources/test_helpers_events.py
Library    resources/test_helper_pulsar.py
Library    utils/json_helpers.py
Library    resources/api/pulsar/pulsar_cleanup.py
Library    ExceptionTracebackListener.py   ${report_created}   ERROR
Library    Collections

*** Variables ***
${client}
${report_created}
${pulsar_client}
${ENV}
${setup}
${factory}
${car_id}
${car_reference}
${agreement_reference}
${events}

*** test cases ***
Verify that there will be an error event when a company car has an invalid license plate
    [Documentation]    Verify that an error event is created when a company car has an invalid license plate.
    [Tags]  C_5790  TODO  Regression  Pulsar  CompanyCar  CompanyCarValidatedPublicEvent
    Given I have created a company and a agreement
    When I set an invalid license plate for the company car
    Then an error event is created internally
    And The pulsar event CompanyCarValidatedPublicEvent is created for ${car_reference} checking on error LICENSE_PLATE

Verify that there will be an error event when there is an incorrect car usage
    [Documentation]    Verify that an error event is created when there is an incorrect car usage.
    [Tags]  C_5791  TODO  Pulsar  CompanyCar  AssignedCompanyCarsValidatedPublicEvent
    Given I have created a company and a agreement
    When I set an incorrect car usage for the company car
    Then an error event is created internally
    And The pulsar event AssignedCompanyCarsValidatedPublicEvent is created for ${car_reference} checking on error USAGE

Verify that there will be an error event when there is an incorrect car type for managing director
    [Documentation]    Verify that an error event is created when there is an incorrect car type assigned for managing director.
    [Tags]  C_5792  TODO  Pulsar  CompanyCar  AssignedCompanyCarsValidatedPublicEvent
    Given I have created a company and an agreement for a managing director
    When I set an incorrect car usage for the company car as managing director
    Then an error event is created internally
    And The pulsar event AssignedCompanyCarsValidatedPublicEvent is created for ${car_reference} checking on error TYPE_OF_WAGE_CALCULATION

Verify that there will be an error event when there is a company car assigned to a flexi worker
    [Documentation]    Verify that an error event is created when there is a company car assigned to a flexi worker.
    [Tags]  C_5793   TODO  Regression  Pulsar  CompanyCar  AssignedCompanyCarsValidatedPublicEvent
    Given I have created a company and an agreement for a flexi worker
    When I assign a company car to a flexi worker
    Then an error event is created internally
    And The pulsar event AssignedCompanyCarsValidatedPublicEvent is created for ${car_reference} checking on error TYPE_OF_WAGE_CALCULATION

*** Keywords ***
Pulsar cleanup
    ${pulsar_client}=  Open Pulsar Client  allow_log=True
    Clean up  env=${ENV}  pulsar_client=${pulsar_client}
    ${pulsar_client}=  Open Pulsar Client
    Set Suite Variable  ${pulsar_client}  ${pulsar_client}

I have created a company and a agreement
    ${c}=  Create Basic Agreement Setup   client=${client}
    Set Suite Variable    ${setup}   ${c}[1]
    Set Suite Variable    ${factory}  ${c}[0]
    Log Dictionary   ${setup}[company]
    Log Dictionary   ${setup}[company_car]
    Log Dictionary   ${setup}[person]
    Log Dictionary   ${setup}[agreement]
    Capture Created Data    company   ${setup}[company]
    Capture Created Data    person   ${setup}[person]
    Capture Created Data    agreement   ${setup}[agreement]
    Set Suite Variable    ${car_id}   ${setup}[company_car][company_car_id]
    Set Suite Variable    ${car_reference}   ${setup}[company_car][company_car_ess_reference]
    Set Suite Variable    ${agreement_reference}   ${setup}[agreement][agreement_ess_reference]

I set an invalid license plate for the company car
    ${r}=  Set Incorrect Company Car  client=${client}   company_car_id=${car_id}
    Should Be Equal As Integers  ${r.status}   204

I set an incorrect car usage for the company car
    ${r}=  Set Incorrect Car Usage  client=${client}   setup=${setup}   car_reference=${car_id}
    Should Be Equal As Integers  ${r.status}   204

I have created a company and an agreement for a managing director
    ${c}=  Create Basic Agreement Setup   client=${client}  agreement_type=managing_director
    Set Suite Variable    ${setup}   ${c}[1]
    Set Suite Variable    ${factory}  ${c}[0]
    Log Dictionary   ${setup}[company]
    Log Dictionary   ${setup}[company_car]
    Log Dictionary   ${setup}[person]
    Log Dictionary   ${setup}[agreement]
    Capture Created Data    company   ${setup}[company]
    Capture Created Data    person   ${setup}[person]
    Capture Created Data    agreement   ${setup}[agreement]
    Set Suite Variable    ${car_id}   ${setup}[company_car][company_car_id]
    Set Suite Variable    ${car_reference}   ${setup}[company_car][company_car_ess_reference]
    Set Suite Variable    ${agreement_reference}   ${setup}[agreement][agreement_ess_reference]

I set an incorrect car usage for the company car as managing director
    ${r}=  Set Incorrect Car Usage For Managing Director  client=${client}   setup=${setup}   car_reference=${car_id}
    Should Be Equal As Integers  ${r.status}   204

I have created a company and an agreement for a flexi worker
    ${c}=  Create Basic Agreement Setup   client=${client}  is_flexi=True
    Set Suite Variable    ${setup}   ${c}[1]
    Set Suite Variable    ${factory}  ${c}[0]
    Log Dictionary   ${setup}[company]
    Log Dictionary   ${setup}[person]
    Log Dictionary   ${setup}[agreement]
    Capture Created Data    company   ${setup}[company]
    Capture Created Data    person   ${setup}[person]
    Capture Created Data    agreement   ${setup}[agreement]
    Set Suite Variable    ${car_id}   ${setup}[company_car][company_car_id]
    Set Suite Variable    ${car_reference}   ${setup}[company_car][company_car_ess_reference]
    Set Suite Variable    ${agreement_reference}   ${setup}[agreement][agreement_ess_reference]

I assign a company car to a flexi worker
    ${r}=  Assign Company Car To Flexi Worker  client=${client}   setup=${setup}   car_reference=${car_id}
    Should Be Equal As Integers  ${r.status}   204

an error event is created internally
    ${event}=   Get Todo event For Company   client=${client}   company_id=${setup}[company][company_id]
    Log List   ${event}
    Should not be empty   ${event}  msg=TODO event not found for the company
    Set Suite Variable    ${events}   ${event}

The pulsar event ${event_type} is created for ${entity_id} checking on error ${key_to_check}
    ${events}=  Pulsar Event Reader For Ess Ref  pulsar_client=${pulsar_client}  env=${ENV}  event_name=${event_type}  ess_reference=${entity_id}
    ${length}=  Get Length  ${events}
    Should Be True   ${length} > 0  msg=f"No todo item found for ${event_type} and key: ${entity_id}"
    ${result}=  Find In Todo Event  todo_events=${events}  ess_ref=${entity_id}  validation_err=${key_to_check}
    Log Dictionary  ${result}
    ${length}=  Get Length  ${result}
    Should Be True   ${length} > 0  msg="No validation error found for: ${key_to_check}"