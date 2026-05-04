*** Settings ***
Documentation     Test for the todos functionality regarding company cars.
Library    Collections
Library    resources/test_helpers_todos.py
Library    resources/test_helpers_events.py
Library    utils/json_helpers.py
Library    api/pulsar/pulsar_cleanup.py
Library    api/pulsar/pulsar_client.py

*** Variables ***
${client}
${ENV}
${setup}
${factory}
${car_id}
${car_reference}
${agreement_reference}
${events}

*** test cases ***
Verify that there will be a TODO when a company car has an invalid license plate
    [Documentation]    Verify that a TODO is created when a company car has an invalid license plate.
    [Tags]  C_5790  TODO   EmployerEmployeeService  Regression
    [Setup]
    Pulsar cleanup
    Given I have created a company and a agreement
    When I set an invalid license plate for the company car
    Then A TODO event is created
    And The TODO event contains the correct error license plate
    And The pulsar TODO event is created for CompanyCarValidatedPublicEvent and ${car_reference} checking LICENSE_PLATE

Verify that there will be a TODO when there is an incorrect car usage
    [Documentation]    Verify that a TODO is created when there is an incorrect car usage.
    [Tags]  C_5791    TODO   EmployerEmployeeService
    [Setup]
    Pulsar cleanup
    Given I have created a company and a agreement
    When I set an incorrect car usage for the company car
    Then A TODO event is created
    And The TODO event contains the correct error usage
    And The pulsar TODO event is created for AssignedCompanyCarsValidatedPublicEvent and ${car_reference} checking USAGE

Verify that there will be a TODO when there is an incorrect car type for managing director
    [Documentation]    Verify that a TODO is created when there is an incorrect car type assigned for managing director.
    [Tags]  C_5792    TODO   EmployerEmployeeService
    [Setup]
    Pulsar cleanup
    Given I have created a company and a agreement for a managing director
    When I set an incorrect car usage for the company car as managing director
    Then A TODO event is created
    And The TODO event contains the correct error type of wage calculation
    And The pulsar TODO event is created for AssignedCompanyCarsValidatedPublicEvent and ${car_reference} checking TYPE_OF_WAGE_CALCULATION

Verify that there will be a TODO when there is an company car assigned to a flexi worker
    [Documentation]    Verify that a TODO is created when there is an company car assigned to a flexi worker.
    [Tags]  C_5793   TODO   EmployerEmployeeService  Regression
    [Setup]
    Pulsar cleanup
    Given I have created a company and a agreement for a flexi worker
    When I assign a company car to a flexi worker
    Then A TODO event is created
    And The TODO event contains the correct error type of wage calculation
    And The pulsar TODO event is created for AssignedCompanyCarsValidatedPublicEvent and ${car_reference} checking TYPE_OF_WAGE_CALCULATION

*** Keywords ***
Pulsar cleanup
    Clean up  env=${ENV}

I have created a company and a agreement
    ${c}=  Create Basic Agreement Setup   client=${client}
    Set Suite Variable    ${setup}   ${c}[1]
    Set Suite Variable    ${factory}  ${c}[0]
    Log Dictionary   ${setup}[company]
    Log Dictionary   ${setup}[company_car]
    Log Dictionary   ${setup}[person]
    Log Dictionary   ${setup}[agreement]
    Set Suite Variable    ${car_id}   ${setup}[company_car][company_car_id]
    Set Suite Variable    ${car_reference}   ${setup}[company_car][company_car_ess_reference]
    Set Suite Variable    ${agreement_reference}   ${setup}[agreement][agreement_ess_reference]

I set an invalid license plate for the company car
    ${r}=  Set Incorrect Company Car  client=${client}   company_car_ess_ref=${car_reference}
    Should Be Equal As Integers  ${r.status}   204

I set an incorrect car usage for the company car
    ${r}=  Set Incorrect Car Usage  client=${client}   setup=${setup}   car_reference=${car_reference}
    Should Be Equal As Integers  ${r.status}   204


I have created a company and a agreement for a managing director
    ${c}=  Create Basic Agreement Setup   client=${client}  agreement_type=managing_director
    Set Suite Variable    ${setup}   ${c}[1]
    Set Suite Variable    ${factory}  ${c}[0]
    Log Dictionary   ${setup}[company]
    Log Dictionary   ${setup}[company_car]
    Log Dictionary   ${setup}[person]
    Log Dictionary   ${setup}[agreement]
    Set Suite Variable    ${agreement_reference}   ${setup}[agreement][agreement_ess_reference]
    Set Suite Variable    ${car_reference}   ${setup}[company_car][company_car_ess_reference]

I set an incorrect car usage for the company car as managing director
    ${r}=  Set Incorrect Car Usage For Managing Director  client=${client}   setup=${setup}   car_reference=${car_reference}
    Should Be Equal As Integers  ${r.status}   204

I have created a company and a agreement for a flexi worker
    ${c}=  Create Basic Agreement Setup   client=${client}  is_flexi=True
    Set Suite Variable    ${setup}   ${c}[1]
    Set Suite Variable    ${factory}  ${c}[0]
    Log Dictionary   ${setup}[company]
    Log Dictionary   ${setup}[person]
    Log Dictionary   ${setup}[agreement]
    Set Suite Variable    ${agreement_reference}   ${setup}[agreement][agreement_ess_reference]
    Set Suite Variable    ${car_reference}   ${setup}[company_car][company_car_ess_reference]

I assign a company car to a flexi worker
    ${r}=  Assign Company Car To Flexi Worker  client=${client}   setup=${setup}   car_reference=${car_reference}
    Should Be Equal As Integers  ${r.status}   204

A TODO event is created
    ${event}=   Get Todo event For Company   client=${client}   company_id=${setup}[company][company_id]
    Log List   ${event}
    Should not be empty   ${event}  msg=TODO event not found for the company
    Set Suite Variable    ${events}   ${event}

The TODO event contains the correct error ${error_to_check}
    ${event}=  Find Todo Event For Company  todo_events=${events}   company_ess_reference=${setup}[company][company_ess_reference]   error_to_check=${error_to_check}
    Should Not Be Empty   ${event}  msg=TODO event with the expected error ${error_to_check} not found
    Log Dictionary   ${event}

The pulsar TODO event is created for ${event_type} and ${entity_id} checking ${key_to_check}
    ${events}=  Pulsar Event Reader For Ess Ref  env=${ENV}  event_name=${event_type}  ess_reference=${entity_id}
    ${length}=  Get Length  ${events}
    Should Be True   ${length} > 0  msg=f"No todo item found for ${event_type} and key: ${entity_id}"
    FOR    ${event}    IN    @{events}
        Log Dictionary  ${event}
        ${result}=  Find In Dictionary  dictionary=${event}  searchString=${event_type}
        ${length}=  Get Length  ${result}
        Should Be True  ${length}>0  msg="No message found with type: ${event_type}"
        Should Contain   ${event}[validationErrors][0][valueByKey]   ${key_to_check}   msg=The TODO event does not contain the expected key ${key_to_check} in the validation errors
    END
    