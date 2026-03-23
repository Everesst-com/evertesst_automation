*** Settings ***
Documentation     Test for the todos functionality regarding company cars.
Library    Collections
Library    resources/test_helpers_todos.py
Library    resources/test_helpers_events.py

*** Variables ***
${client}
${setup}
${factory}
${car_id}
${car_reference}
${agreement_reference}

*** test cases ***
Verify that there will be a TODO when a company car has an invalid license plate
    [Documentation]    Verify that a TODO is created when a company car has an invalid license plate.
    [Tags]  C_5790  TODO   EmployerEmployeeService  Regression
    Given I have created a company and a agreement
    When I set an invalid license plate for the company car
    Then A TODO event is created for CompanyCarValidatedPublicEvent and ${car_id} and id field ${None} checking LICENSE_PLATE

Verify that there will be a TODO when there is an incorrect car usage
    [Documentation]    Verify that a TODO is created when there is an incorrect car usage.
    [Tags]  C_5791    TODO   EmployerEmployeeService
    Given I have created a company and a agreement
    When I set an incorrect car usage for the company car
    Then A TODO event is created for AssignedCompanyCarsValidatedPublicEvent and ${agreement_reference} and id field agreementEssReference checking USAGE

Verify that there will be a TODO when there is an incorrect car type for managing director
    [Documentation]    Verify that a TODO is created when there is an incorrect car type assigned for managing director.
    [Tags]  C_5792    TODO   EmployerEmployeeService
    Given I have created a company and a agreement for a managing director
    When I set an incorrect car usage for the company car as managing director
    Then A TODO event is created for AssignedCompanyCarsValidatedPublicEvent and ${agreement_reference} and id field agreementEssReference checking TYPE_OF_WAGE_CALCULATION

Verify that there will be a TODO when there is an company car assigned to a flexi worker
    [Documentation]    Verify that a TODO is created when there is an company car assigned to a flexi worker.
    [Tags]  C_5793   TODO   EmployerEmployeeService  Regression
    Given I have created a company and a agreement for a flexi worker
    When I assign a company car to a flexi worker
    Then A TODO event is created for AssignedCompanyCarsValidatedPublicEvent and ${agreement_reference} and id field agreementEssReference checking TYPE_OF_WAGE_CALCULATION

*** Keywords ***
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

A TODO event is created for ${event_type} and ${entity_id} and id field ${id_field} checking ${key_to_check}
    Log  Verifying TODO event for event_type=${event_type} with entity_id=${entity_id} using id_field=${id_field} and checking if key ${key_to_check} exists
    ${event}=  Get Todo Events   client=${client}   event_type=${event_type}   entity_id=${entity_id}   id_field=${id_field}
    Should Not Be Empty   ${event}   msg=TODO event not found
    Log Dictionary   ${event}
    ${length}=  Get Length   ${event}[validationErrors]
    Should Be True   ${length} > 0
    Should Contain   ${event}[validationErrors][0][valueByKey]   ${key_to_check}   msg=The TODO event does not contain the expected key ${key_to_check} in the validation errors