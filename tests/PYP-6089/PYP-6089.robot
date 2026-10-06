*** Settings ***
Documentation     PYP-6089 Employer process-wachtrij: per werkgever loopt maar één employer process tegelijk.

Resource       resources/wages.resource
Library        resources/test_helpers_employer_process.py
Library        Collections

*** Variables ***
${client}
${result}
${factory}
${start_date}
${wage_period_end_date}
${employer}
${employer_b}
${process}
${PROCESS_TIMEOUT}    5 min

*** Test Cases ***
A wage finalization starts a new employer process
    [Tags]    C_TODO    PYP-6089    EmployerProcess    WhiteCollar    WIP
    Given I have created a company, an employee and an agreement
    When I finalize the wages for the employee
    Then a new employer process is started for ${employer}

The employer process finishes and the queue stays empty
    [Tags]    C_TODO    PYP-6089    EmployerProcess    WhiteCollar    WIP
    Given I have created a company, an employee and an agreement
    When I finalize the wages for the employee
    Then the employer process becomes FINISHED
    And the employer process queue is empty

A trigger is queued when a process is already active
    [Tags]    C_TODO    PYP-6089    EmployerProcess    WhiteCollar    WIP
    Given I have created a company, an employee and an agreement
    And I finalize the wages for the employee
    And the employer process is ACTIVE
    When the target group deduction rights of the employer change
    Then no new employer process is started
    And the employer process queue contains 1 item(s)
    And the queued process starts after the active process finishes

Processes of different employers do not block each other
    [Tags]    C_TODO    PYP-6089    EmployerProcess    WhiteCollar    WIP
    Given I have created a company, an employee and an agreement
    And I have created a second company, an employee and an agreement
    And I finalize the wages for the employee
    And the employer process is ACTIVE
    When I finalize the wages for the employee of the second company
    Then a new employer process is started for ${employer_b}
    And the employer process queue is empty

*** Keywords ***
I have created a company, an employee and an agreement
    ${e}=    Create employer setup    prefix=ep
    Set Test Variable    ${employer}    ${e}
    Set Test Variable    ${factory}    ${e}[factory]
    Set Test Variable    ${result}    ${e}[result]
    Set Test Variable    ${start_date}    ${e}[start_date]
    Set Test Variable    ${wage_period_end_date}    ${e}[wage_period_end_date]

I have created a second company, an employee and an agreement
    ${e}=    Create employer setup    prefix=epb
    Set Test Variable    ${employer_b}    ${e}

I finalize the wages for the employee of the second company
    ${r}=    Finalize Employee Wages    factory=${employer_b}[factory]
    ...    wage_period_end_date=${employer_b}[wage_period_end_date]    start_date=${employer_b}[start_date]
    Should Not Be Empty    ${r}[periods_processed]    msg=No calculation found

the employer process is ACTIVE
    Wait Until Keyword Succeeds    ${PROCESS_TIMEOUT}    2 s    a new process of ${employer} has status ACTIVE

the target group deduction rights of the employer change
    Change Employer Target Group Deduction Rights    client=${client}
    ...    company_ess_reference=${result}[company][company_ess_reference]    start_date=${start_date}

a new employer process is started for ${e}
    Wait Until Keyword Succeeds    ${PROCESS_TIMEOUT}    10 s    a new process of ${e} has status ACTIVE|FINISHED
    Should Be Equal As Integers    ${process}[version]    ${{ $e['previous_version'] + 1 }}
    ...    msg=The new employer process should have the next version
    Should Not Be Empty    ${process}[processName]

no new employer process is started
    ${p}=    Get Latest Employer Process    client=${client}    employer_id=${employer}[id]
    Log Dictionary    ${p}
    Should Be Equal As Integers    ${p}[version]    ${process}[version]    msg=A new employer process was started instead of queued

the employer process becomes FINISHED
    Wait Until Keyword Succeeds    ${PROCESS_TIMEOUT}    10 s    a new process of ${employer} has status FINISHED

the queued process starts after the active process finishes
    Set To Dictionary    ${employer}    previous_version=${process}[version]
    Wait Until Keyword Succeeds    ${PROCESS_TIMEOUT}    10 s    a new process of ${employer} has status ACTIVE|FINISHED
    the employer process queue is empty

the employer process queue is empty
    the employer process queue contains 0 item(s)

the employer process queue contains ${count} item(s)
    ${queue}=    Get Employer Process Queue    client=${client}    employer_id=${employer}[id]
    Log List    ${queue}
    Length Should Be    ${queue}    ${count}    msg=The employer process queue should contain ${count} item(s)

# --- helpers ---
Create employer setup
    [Arguments]    ${prefix}
    ${end_date}=    Get Date    month=1    day=31
    ${c}=    Create Base Setup    client=${client}    prefix=${prefix}    wage_validation_end_date=${end_date}
    Should Not Be Empty    ${c}[1][wage_validation][results]    msg=The wage validation results should not be empty
    ${id}=    Set Variable    ${c}[1][company][company_id]
    ${p}=    Get Latest Employer Process    client=${client}    employer_id=${id}
    Log Dictionary    ${p}
    ${version}=    Get From Dictionary    ${p}    version    default=${0}
    ${e}=    Create Dictionary    factory=${c}[0]    result=${c}[1]    start_date=${c}[2]
    ...    wage_period_end_date=${end_date}    id=${id}    previous_version=${version}
    RETURN    ${e}

a new process of ${e} has status ${status}
    ${p}=    Get Latest Employer Process    client=${client}    employer_id=${e}[id]
    Log Dictionary    ${p}
    Should Not Be Empty    ${p}    msg=No employer process found for ${e}[id]
    Should Be True    ${p}[version] > ${e}[previous_version]    msg=No new employer process yet
    Should Match Regexp    ${p}[status]    ^(${status})$
    Set Test Variable    ${process}    ${p}
