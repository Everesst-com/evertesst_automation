*** Settings ***
Documentation     Test suite for consecutive agreements
Resource   tests/resources/pulsar.resource
Resource   tests/resources/wages.resource

Test Setup  Pulsar cleanup
Test Teardown  Close Pulsar Client  ${pulsar_client}

*** Variables ***
${client}

*** Test Cases ***
I can create a new agreement after the previous the wage calculation is happening correctly
    [Documentation]  This test case is to verify that the wage calculation is happening correctly for a person with multiple agreements with the same joint committee.
    [Tags]  WhiteCollar  MultipleAgreements  C_13246  Pulsar
    Given I create a company, an employee and a white collar contract for that employee for Joint committee 200
    When I create a new agreement for the same employee and company with joint committee 200
    And I wait for the wage calculation
    Then the calculation contains values for the new employment
    And The pulsar WageCalculationCalculatedPublicEvent event should contain data with reference ${result}[company][company_ess_reference]

I can create a new agreement after the previous the wage calculation is happening correctly for a person becoming a sales representative
    [Documentation]  This test case is to verify that the wage calculation is happening correctly for a person becoming a sales representative
    [Tags]  WhiteCollar  MultipleAgreements  C_16596  salesRepresentative  Pulsar
    Given I create a company, an employee and a white collar contract for that employee for Joint committee 200
    When I create a new agreement for the same employee and company but will be sales rep with joint committee 200
    And I wait for the wage calculation
    Then the calculation contains values for the new employment
    And The pulsar WageCalculationCalculatedPublicEvent event should contain data with reference ${result}[company][company_ess_reference]
    And The event contains the salesRepresentative flag set to True

I can create a new agreement after the previous the wage calculation is happening correctly for a person with 2 sales representative agreements
    [Documentation]  This test case is to verify that the wage calculation is happening correctly for a person with 2 sales representative agreements
    [Tags]  WhiteCollar  MultipleAgreements  C_16597  salesRepresentative  Pulsar
    Given I create a company, an employee and a agreement for a sales representative with Joint committee 200
    When I create a new agreement for the same employee and company but will be sales rep with joint committee 200
    And I wait for the wage calculation
    Then the calculation contains values for the new employment
    And The pulsar WageCalculationCalculatedPublicEvent event should contain data with reference ${result}[company][company_ess_reference]
    And The event contains the salesRepresentative flag set to True
    And I change the wage period to the new agreement period
    And The pulsar WageCalculationCalculatedPublicEvent event should contain data with reference ${result}[company][company_ess_reference]
    And The event contains the salesRepresentative flag set to True

I can create a new fexi agreement after the previous flexi contract
    [Documentation]
    [Tags]  Flexi  MultipleAgreements  Pulsar
    Given I create a company, an employee with a flexi agreement for joint committee 200
    When I create a new agreement for the same employee and company but will be flexi with joint committee 200
    And I wait for the wage calculation
    Then the calculation contains values for the new employment
    And The pulsar WageCalculationCalculatedPublicEvent event should contain data with reference ${result}[company][company_ess_reference]

*** Keywords ***
I create a company, an employee and a white collar contract for that employee for Joint committee ${joint_committee}
    ${start_date}=  Get Date  day=1  month=1
    ${end_date}=  Get Date  day=31  month=3
    ${wage_validation_end_date}=  Get Date  day=31  month=1
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=ctst
    ...    start_date=${start_date}
    ...    end_date=${end_date}
    ...    joint_committee=${joint_committee}
    ...    agreement_end_date=${end_date}
    ...    company_end_date=${EMPTY}
    ...    wage_validation_end_date=${wage_validation_end_date}
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Set Test Variable    ${start_date}   ${c}[2]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Should Not Be Empty  ${result}[person][person_id]
    Should Not Be Empty  ${result}[company][company_id]
    Should Not Be Empty  ${result}[agreement][agreement_id]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty

I create a company, an employee and a blue collar contract for that employee for Joint committee ${joint_committee}
    ${start_date}=  Get Date  day=1  month=1
    ${end_date}=  Get Date  day=31  month=5
    ${wage_validation_end_date}=  Get Date  day=31  month=1
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=ctst
    ...    joint_committee=${joint_committee}
    ...    start_date=${start_date}
    ...    end_date=${end_date}
    ...    nature_of_work=BLUE_COLLAR
    ...    agreement_end_date=${end_date}
    ...    company_end_date=${EMPTY}
    ...    wage_validation_end_date=${wage_validation_end_date}
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Set Test Variable    ${start_date}   ${c}[2]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Should Not Be Empty  ${result}[person][person_id]
    Should Not Be Empty  ${result}[company][company_id]
    Should Not Be Empty  ${result}[agreement][agreement_id]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty

I create a company, an employee and a agreement for a sales representative with Joint committee ${joint_committee}
    ${start_date}=  Get Date  day=1  month=1
    ${end_date}=  Get Date  day=31  month=7
    ${wage_validation_end_date}=  Get Date  day=31  month=1
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=ctst
    ...    joint_committee=${joint_committee}
    ...    start_date=${start_date}
    ...    end_date=${end_date}
    ...    agreement_end_date=${end_date}
    ...    company_end_date=${EMPTY}
    ...    wage_validation_end_date=${wage_validation_end_date}
    ...    sales_representative=True
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Set Test Variable    ${start_date}   ${c}[2]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Should Not Be Empty  ${result}[person][person_id]
    Should Not Be Empty  ${result}[company][company_id]
    Should Not Be Empty  ${result}[agreement][agreement_id]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty

I create a new agreement for the same employee and company with joint committee ${joint_committee}
    ${start_date}=  Get Date  day=2  month=6
    ${wage_period_end_date}=  Get Date   day=31  month=7
    ${result}=  Start New Agreement
    ...    factory=${factory}
    ...    agreement_ess_ref=${result}[agreement][agreement_ess_reference]
    ...    start_date=${start_date}
    ...    joint_committee=${joint_committee}
    Log Dictionary  ${result}
    Set Test Variable  ${wage_period_end_date}  ${wage_period_end_date}

I create a company, an employee with a flexi agreement for joint committee ${joint_committee}
    ${start_date}  Get Date  month=1   day=1
    ${end_date}    Get Date  month=3  day=31
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=flxtst  
    ...    start_date=${start_date}
    ...    end_date=${end_date}
    ...    wage_validation_end_date=${end_date}
    ...    company_end_date=${EMPTY}
    ...    joint_committee=${joint_committee}
    ...    is_flexi=True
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
    #Should Not Be Empty  ${result}[wage_validation][results]  msg=The wage validation results should not be empty

I create a new agreement for the same employee and company but will be flexi with joint committee ${joint_committee}
    ${start_date}=  Get Date  day=1  month=4
    ${end_date}    Get Date  month=6  day=30
    ${wage_period_end_date}=  Get Date   day=30  month=11
    ${result}=  Start New Agreement
    ...    factory=${factory}
    ...    agreement_ess_ref=${result}[agreement][agreement_ess_reference]
    ...    start_date=${start_date}
    ...    end_date=${end_date}
    ...    joint_committee=${joint_committee}
    ...    is_flexi=True
    Log Dictionary  ${result}
    Set Test Variable  ${wage_period_end_date}  ${wage_period_end_date}

I create a new agreement for the same employee and company but will be sales rep with joint committee ${joint_committee}
    ${start_date}=  Get Date  day=1  month=8
    ${wage_period_end_date}=  Get Date   day=31  month=8
    ${result}=  Start New Agreement
    ...    factory=${factory}
    ...    agreement_ess_ref=${result}[agreement][agreement_ess_reference]
    ...    start_date=${start_date}
    ...    joint_committee=${joint_committee}
    ...    sales_representative=True
    Log Dictionary  ${result}
    Set Test Variable  ${wage_period_end_date}  ${wage_period_end_date}

the calculation contains values for the new employment
    Log List  ${wage_results}
    ${length}=  Get Length  ${wage_results}
    Should Be True  ${length}>0   msg="No wage calculation found"

I change the wage period to the new agreement period
    ${wage_validation_end_date}=  Get Date  day=31  month=8
    Set Test Variable  ${wage_period_end_date}  ${wage_validation_end_date}

The event contains the salesRepresentative flag set to False
    FOR    ${event}    IN    @{events}
        Log Dictionary  ${event}[payload]
        ${data}=  Find object by key  ${event}[payload]  salesRepresentative
        Log  ${data}
        Should Be Equal As Strings  ${data}  False
    END

The event contains the salesRepresentative flag set to True
    FOR    ${event}    IN    @{events}
        Log Dictionary  ${event}[payload]
        ${data}=  Find object by key  ${event}[payload]  salesRepresentative
        Log  ${data}
        Should Be Equal As Strings  ${data}  True
    END