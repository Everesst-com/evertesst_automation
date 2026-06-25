*** Settings ***
Documentation     Test for the error functionality regarding employees.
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
${person}
${person_id}
${factory}
${company}
${events}

*** test cases ***
Verify that there will be an error event when an employee changes address to an incorrect address
    [Documentation]    Verify that an error event is created when an employee changes their address to an incorrect address.
    [Tags]  C_5836  TODO    PersonValidatedPublicEvent   Pulsar
    Given I have a created an employee
    When I change the employee's address
    Then an error event is created internally
    And The pulsar event PersonValidatedPublicEvent is created for ${person_id} checking on error ADDRESS_COUNTRY_CODE

Verify that there will be no error event when an employee changes civil state to a correct value
    [Documentation]    Verify that no error event is created when an employee changes their civil state to a correct value.
    [Tags]  C_5837  TODO   PersonValidatedPublicEvent   Pulsar
    Given I have a created an employee
    When I change the employee's civil state to an incorrect value
    Then an error event is created internally
    And The pulsar event PersonValidatedPublicEvent is created for ${person_id} checking on error CIVIL_STATE

Verify that there will be an error event when there is an invalid involuntary part time
    [Documentation]    Verify that an error event is created when there is an invalid involuntary part time.
    [Tags]  C_5838  TODO   InvoluntaryPartTimesValidatedPublicEvent  Pulsar
    Given I have a created an employee
    When I create an invalid involuntary part time for the employee
    Then an error event is created internally
    And The pulsar event InvoluntaryPartTimesValidatedPublicEvent is created for ${person_id} checking on error CODE

Verify that there will be an error event when there is a fiscal volunteerism amount validation
    [Documentation]    Verify that an error event is created when there is a fiscal volunteerism amount validation.
    [Tags]  C_5839   TODO   FiscalVolunteerismsValidatedPublicEvent  Pulsar
    Given I have a created an employee
    When I create an invalid fiscal volunteerism amount for the employee
    Then an error event is created internally
    And The pulsar event FiscalVolunteerismsValidatedPublicEvent is created for ${person_id} checking on error AMOUNT

Verify that there will be an error event when an employee changes regions to an incorrect region
    [Documentation]    Verify that an error event is created when an employee changes their region to an incorrect region.
    [Tags]   C_5840  TODO   BelgianRegionsValidatedPublicEvent  Pulsar
    Given I have a created an employee
    When I change the employee's region to an incorrect region
    Then an error event is created internally
    And The pulsar event BelgianRegionsValidatedPublicEvent is created for ${person_id} checking on error BELGIAN_REGION

Verify that there will be an error event per error when multiple errors are present
    [Documentation]    Verify that multiple error events are created when multiple errors are present.
    [Tags]   C_5841   TODO   PersonValidatedPublicEvent  Pulsar
    Given I have a created an employee
    When There are multiple errors for the employee
    Then an error event is created internally
    And The pulsar event PersonValidatedPublicEvent is created for ${person_id} checking all errors
    
*** Keywords ***
Pulsar cleanup
    ${pulsar_client}=  Open Pulsar Client  allow_log=True
    Clean up  env=${ENV}  pulsar_client=${pulsar_client}
    ${pulsar_client}=  Open Pulsar Client
    Set Suite Variable  ${pulsar_client}  ${pulsar_client}

I have a created an employee
    ${c}=    Create Basic Person   client=${client}
    Set Suite Variable    ${person}   ${c}[1]
    Set Suite Variable    ${factory}  ${c}[0]
    Set Suite Variable    ${company}  ${c}[2]
    Set Suite Variable    ${person_id}  ${person}[person_id]
    Capture Created Data    company   ${company}
    Capture Created Data    person   ${person}

I change the employee's address
    ${r}=  Set Incorrect Address For Employee   client=${client}   person_id=${person_id}
    Should Be Equal As Integers  ${r.status}   204

I change the employee's civil state to an incorrect value
    ${r}=  Set Incorrect Civil State For Employee   client=${client}   person_id=${person_id}
    Should Be Equal As Integers  ${r.status}   204

I create an invalid involuntary part time for the employee
    ${r}=  Set Incorrect Involuntary Part Time For Employee   client=${client}   person_id=${person_id}
    Should Be Equal As Integers  ${r.status}   204

I create an invalid fiscal volunteerism amount for the employee
    ${r}=  Set Incorrect Fiscal Volunteerism Amount For Employee  client=${client}   person_id=${person_id}
    Should Be Equal As Integers  ${r.status}   204

I change the employee's region to an incorrect region
    ${r}=  Set Incorrect Region For Employee   client=${client}   person_id=${person_id}
    Should Be Equal As Integers  ${r.status}   204

There are multiple errors for the employee
    ${r}=  Set Multiple Errors For Employee   client=${client}   person_id=${person_id}
    Should Be Equal As Integers  ${r.status}   204

an error event is created internally
    ${event}=   Get Todo Event For Company  client=${client}   company_id=${company}[company_id]
    Log List   ${event}
    Should not be empty   ${event}  msg=TODO event not found for the person
    Set Suite Variable   ${events}   ${event}

The TODO event contains the correct error ${error_to_check}
    ${event}=  Find Todo Event For Company  todo_events=${events}   company_ess_reference=${company}[company_ess_reference]
    Should Not Be Empty   ${event}  msg=TODO event with the expected error ${error_to_check} not found
    Log Dictionary   ${event}

The pulsar event ${event_type} is created for ${entity_id} checking on error ${key_to_check}
    ${events}=  Pulsar Event Reader For Ess Ref  pulsar_client=${pulsar_client}  env=${ENV}  event_name=${event_type}  ess_reference=${entity_id}
    ${length}=  Get Length  ${events}
    Should Be True   ${length} > 0  msg=f"No todo item found for ${event_type} and key: ${entity_id}"
    ${result}=  Find In Todo Event  todo_events=${events}  ess_ref=${entity_id}  validation_err=${key_to_check}
    Log Dictionary  ${result}
    ${length}=  Get Length  ${result}
    Should Be True   ${length} > 0  msg="No validation error found for: ${key_to_check}"

The pulsar event ${event_type} is created for ${entity_id} checking all errors
    ${events}=  Pulsar Event Reader For Ess Ref  pulsar_client=${pulsar_client}  env=${ENV}  event_name=${event_type}  ess_reference=${entity_id}
    ${length}=  Get Length  ${events}
    Should Be True   ${length} > 0  msg=f"No todo item found for ${event_type} and key: ${entity_id}"
    ${result}=  Find In Todo Event  todo_events=${events}  ess_ref=${entity_id}  validation_err=OTHER_DEPENDENTS
    Log Dictionary  ${result}
    ${length}=  Get Length  ${result}
    Should Be True   ${length} > 0  msg="No validation error found for: OTHER_DEPENDENTS"
    ${result}=  Find In Todo Event  todo_events=${events}  ess_ref=${entity_id}  validation_err=PARTNER_INCOME_CODE
    Log Dictionary  ${result}
    ${length}=  Get Length  ${result}
    Should Be True   ${length} > 0  msg="No validation error found for: PARTNER_INCOME_CODE"