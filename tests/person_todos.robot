*** Settings ***
Documentation     Test for the todos functionality regarding employees.
Library    Collections
Library    resources/test_helpers_todos.py
Library    resources/test_helpers_events.py
Library    utils/json_helpers.py
Library    api/pulsar/pulsar_cleanup.py
Library    api/pulsar/pulsar_client.py

*** Variables ***
${client}
${ENV}
${person}
${factory}
${company}
${events}

*** test cases ***
Verify that there will be a TODO when an employee changes address to an incorrect address
    [Documentation]    Verify that a TODO is created when an employee changes their address to an incorrect address.
    [Tags]  C_5836  TODO    EmployerEmployeeService
    [Setup]
    Pulsar cleanup
    Given I have a created an employee
    When I change the employee's address
    Then A TODO event is created
    And The TODO event contains the correct error address
    And The pulsar TODO event is created for PersonValidatedPublicEvent and ${person} checking ADDRESS_COUNTRY_CODE

Verify that there will be no TODO when an employee changes civil state to a correct value
    [Documentation]    Verify that no TODO is created when an employee changes their civil state to a correct value.
    [Tags]  C_5837  TODO   EmployerEmployeeService
    [Setup]
    Pulsar cleanup
    Given I have a created an employee
    When I change the employee's civil state to an incorrect value
    Then A TODO event is created
    And The TODO event contains the correct error civil state
    And The pulsar TODO event is created for PersonValidatedPublicEvent and ${person} checking CIVIL_STATE

Verify that there will be a TODO when there is an invalid involuntary part time
    [Documentation]    Verify that a TODO is created when there is an invalid involuntary part time.
    [Tags]  C_5838  TODO   EmployerEmployeeService
    [Setup]
    Pulsar cleanup
    Given I have a created an employee
    When I create an invalid involuntary part time for the employee
    Then A TODO event is created
    And The TODO event contains the correct error involuntary part time
    And The pulsar TODO event is created for InvoluntaryPartTimesValidatedPublicEvent and ${person} checking CODE

Verify that there will be a TODO when there is an fiscal volunteerism amount validation
    [Documentation]    Verify that a TODO is created when there is an fiscal volunteerism amount validation.
    [Tags]  C_5839   TODO   EmployerEmployeeService
    [Setup]
    Pulsar cleanup
    Given I have a created an employee
    When I create an invalid fiscal volunteerism amount for the employee
    Then A TODO event is created
    And The TODO event contains the correct error fiscal volunteerism amount
    And The pulsar TODO event is created for FiscalVolunteerismsValidatedPublicEvent and ${person} checking AMOUNT

Verify that there will be a TODO when an employee changes regions to an incorrect region
    Skip   Feature flag disabled
    [Documentation]    Verify that a TODO is created when an employee changes their region to an incorrect region.
    [Tags]   C_5840  TODO   EmployerEmployeeService
    [Setup]
    Pulsar cleanup
    Given I have a created an employee
    When I change the employee's region to an incorrect region
    Then A TODO event is created
    And The TODO event contains the correct error region
    And The pulsar TODO event is created for BelgianRegionsValidatedPublicEvent and ${person} checking BELGIAN_REGION

Verify that there will be a TODO per error when multiple errors are present
    [Documentation]    Verify that multiple TODOs are created when multiple errors are present.
    [Tags]   C_5841   TODO   EmployerEmployeeService
    Given I have a created an employee
    When There are multiple errors for the employee
    Then A TODO event is created
    And The TODO event contains the correct error address

*** Keywords ***
Pulsar cleanup
    Clean up  env=${ENV}

I have a created an employee
    ${c}=    Create Basic Person   client=${client}
    Set Suite Variable    ${person}   ${c}[1]
    Set Suite Variable    ${factory}  ${c}[0]
    Set Suite Variable    ${company}  ${c}[2]

I change the employee's address
    ${r}=  Set Incorrect Address For Employee   client=${client}   person_ess_ref=${person["person_ess_reference"]}
    Should Be Equal As Integers  ${r.status}   204

I change the employee's civil state to an incorrect value
    ${r}=  Set Incorrect Civil State For Employee   client=${client}   person_ess_ref=${person["person_ess_reference"]}
    Should Be Equal As Integers  ${r.status}   204

I create an invalid involuntary part time for the employee
    ${r}=  Set Incorrect Involuntary Part Time For Employee   client=${client}   person_ess_ref=${person["person_ess_reference"]}
    Should Be Equal As Integers  ${r.status}   204

I create an invalid fiscal volunteerism amount for the employee
    ${r}=  Set Incorrect Fiscal Volunteerism Amount For Employee  client=${client}   person_ess_ref=${person["person_ess_reference"]}
    Should Be Equal As Integers  ${r.status}   204

I change the employee's region to an incorrect region
    ${r}=  Set Incorrect Region For Employee   client=${client}   person_ess_ref=${person["person_ess_reference"]}
    Should Be Equal As Integers  ${r.status}   204

There are multiple errors for the employee
    ${r}=  Set Multiple Errors For Employee   client=${client}   person_ess_ref=${person["person_ess_reference"]}
    Should Be Equal As Integers  ${r.status}   204

A TODO event is created
    ${event}=   Get Todo Event For Company  client=${client}   company_id=${company}[company_id]
    Log List   ${event}
    Should not be empty   ${event}  msg=TODO event not found for the person
    Set Suite Variable   ${events}   ${event}

The TODO event contains the correct error ${error_to_check}
    ${event}=  Find Todo Event For Company  todo_events=${events}   company_ess_reference=${company}[company_ess_reference]   error_to_check=${error_to_check}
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