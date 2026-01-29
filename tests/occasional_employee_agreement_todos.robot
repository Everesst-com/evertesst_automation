*** Settings ***
Documentation     Test for the todos functionality regarding occasional employee agreements.
Library    Collections
Library    resources/test_helpers_todos.py

*** Variables ***
${client}
${factory}
${setup}
${agreement_reference}

*** test cases ***
Verify that there will be a TODO when there is an invalid basic wage type
    [Documentation]    Verify that a TODO is created when there is an invalid basic wage type.
    [Tags]    TODO   EmployerEmployeeService    OccasionalEmployee
    Given I have created a company and a agreement for an occasional employee
    When I set an invalid basic wage type for the occasional employee
    Then A TODO event is created  event_type=BasicWagesValidatedPublicEvent   entity_id=${agreement_reference}  key_to_check=FULL_TIME_BASIC_WAGE  id_field=agreementEssReference


*** Keywords ***
I have created a company and a agreement for an occasional employee
    ${c}=  Create Basic Agreement Setup  client=${client}   is_flexi=True
    Set Suite Variable  ${setup}  ${c}
    Set Suite Variable  ${factory}  ${setup}[factory]
    Log Dictionary   ${setup}[company]
    Log Dictionary   ${setup}[person]
    Log Dictionary   ${setup}[agreement]
    Set Suite Variable    ${agreement_reference}   ${setup}[agreement][agreement_ess_reference]

I set an invalid basic wage type for the occasional employee
    ${r}=  Set Incorrect Basic Wage For Agreement  client=${client}   setup=${setup}
    Should Be Equal As Integers  ${r.status}   204 

A TODO event is created
    [Arguments]   ${event_type}   ${key_to_check}   ${entity_id}    ${id_field}
    ${event}=  Get Todo Event   factory=${factory}   event_type=${event_type}   entity_id=${entity_id}   id_field=${id_field}
    Should Not Be Empty   ${event}
    Log Dictionary   ${event}
    Should Contain   ${event}[validationErrors][0][valueByKey]   ${key_to_check}