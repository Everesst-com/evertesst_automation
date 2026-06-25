*** Settings ***
Documentation      Tests for debts with different manners of calculation
Library            resources/test_helpers.py
Library            resources/test_helpers_events.py
Library            resources/test_helpers_wages.py
Library            ExceptionTracebackListener.py   ${report_created}   ERROR
Library            Collections


*** Variables ***
${client}
${report_created} 
${result}
${factory}
${start_date}
${wage_validation_end_date}
${event_result}
${wage_result}


*** Test Cases ***
Verify that a debt can be created for juridicalProcedure activeWageDelegation and that the settlement event contains the debt information with onHold flag set to False
    [Tags]   C_6794   debt    activeWageDelegation  settlement
    [Documentation]   This test verifies that a debt can be created with mannerOfCalculationWithScales and juridicalProcedure activeWageDelegation 
    ...    and that the settlement event contains the debt information with onHold flag set to False
    Given I have created a company, an employee and a agreement
    When I create a debt for the person with mannerOfCalculationWithScales and juridicalProcedure activeWageDelegation
    And I finalize the wages for the employee
    Then The settlement event should contain the debt information with the onHold flag set to ${False}

Verify that a debt can be created for juridicalProcedure AuthenticWageTransfer and that the settlement event contains the debt information with onHold flag set to False
    [Tags]   C_6795  debt    authenticWageTransfer  settlement
    [Documentation]   This test verifies that a debt can be created with mannerOfCalculationWithFixedAmount and juridicalProcedure authenticWageTransfer 
    ...    and that the settlement event contains the debt information with onHold flag set to False
    Given I have created a company, an employee and a agreement
    When I create a debt for the person with mannerOfCalculationWithFixedAmount and juridicalProcedure authenticWageTransfer
    And I finalize the wages for the employee
    Then The settlement event should contain the debt information with the onHold flag set to ${False}

Verify that a debt can be created for juridicalProcedure PrivateDeedWageTransfer with objected False and that the settlement event contains the debt information with onHold flag set to False
    [Tags]   C_6796  debt    privateDeedWageTransfer  settlement
    [Documentation]   This test verifies that a debt can be created with mannerOfCalculationWithFixedAmount and juridicalProcedure privateDeedWageTransfer 
    ...    and that the settlement event contains the debt information with onHold flag set to False
    Given I have created a company, an employee and a agreement
    When I create a debt for the person with mannerOfCalculationWithFixedAmount and juridicalProcedure privateDeedWageTransfer with objected ${False}
    And I finalize the wages for the employee
    Then The settlement event should contain the debt information with the onHold flag set to ${False}

Verify that a debt can be created for juridicalProcedure overdueWageDelegation and that the settlement event contains the debt information with onHold flag set to False
    [Tags]   C_6798  debt    overdueWageDelegation  settlement
    [Documentation]   This test verifies that a debt can be created with mannerOfCalculationWithFullSubjectToDebt and juridicalProcedure overdueWageDelegation
    ...    and that the settlement event contains the debt information with onHold flag set to False
    Given I have created a company, an employee and a agreement
    When I create a debt for the person with mannerOfCalculationWithFullSubjectToDebt and juridicalProcedure overdueWageDelegation
    And I finalize the wages for the employee
    Then The settlement event should contain the debt information with the onHold flag set to ${False}

Verify that a debt can be created for juridicalProcedure wageConfiscation with wageConfiscationState retaining and that the settlement event contains the debt information with onHold flag set to True
    [Tags]   C_6799  debt    wageConfiscation  settlement
    [Documentation]   This test verifies that a debt can be created with mannerOfCalculationWithFullSubjectToDebt and juridicalProcedure wageConfiscation with wageConfiscationState retaining
    ...    and that the settlement event contains the debt information with onHold flag set to True
    Given I have created a company, an employee and a agreement
    When I create a debt for the person with mannerOfCalculationWithFullSubjectToDebt and wageConfiscation and WageConfiscationState retaining with objected ${None}
    And I finalize the wages for the employee
    Then The settlement event should contain the debt information with the onHold flag set to ${True}

Verify that a debt can be created for juridicalProcedure wageConfiscation with wageConfiscationState Executive with objected True and that the settlement event contains the debt information with onHold flag set to True
    [Tags]   C_6800  debt    wageConfiscation  settlement
    [Documentation]   This test verifies that a debt can be created for juridicalProcedure wageConfiscation with wageConfiscationState retaining and objected True
    ...    and that the settlement event contains the debt information with onHold flag set to True
    Given I have created a company, an employee and a agreement
    When I create a debt for the person with mannerOfCalculationWithFullSubjectToDebt and wageConfiscation and WageConfiscationState executive with objected ${True}
    And I finalize the wages for the employee
    Then The settlement event should contain the debt information with the onHold flag set to ${True}

Verify that a debt can be created for juridicalProcedure wageConfiscation and the significationDate set to 5 days before finalization date and the settlement event contains the debt information with onHold flag set to False
    [Tags]   C_6801  debt    wageConfiscation  settlement
    [Documentation]   This test verifies that a debt can be created for juridicalProcedure wageConfiscation with wageConfiscationState retaining and objected False 
    ...    and significationDate set to 5 days before finalization date
    ...    and that the settlement event contains the debt information with onHold flag set to False
    Given I have created a company, an employee and a agreement
    When I create a debt for the person with mannerOfCalculationWithFullSubjectToDebt and wageConfiscation and WageConfiscationState executive with objected ${False} and significationDate is 5 days before finalization date
    And I finalize the wages for the employee
    Then The settlement event should contain the debt information with the onHold flag set to ${False}

Verify that a debt can be created for juridicalProcedure wageConfiscation and the significationDate set to 20 days before finalization date and the settlement event contains the debt information with onHold flag set to False
    Skip  msg=This test is skipped because the signification date is compared with the finalization date
    [Tags]   C_6802  debt    wageConfiscation  settlement
    [Documentation]   This test verifies that a debt can be created for juridicalProcedure wageConfiscation with wageConfiscationState retaining and objected False 
    ...    and significationDate set to 20 days before finalization date
    ...    and that the settlement event contains the debt information with onHold flag set to False
    Given I have created a company, an employee and a agreement
    When I create a debt for the person with mannerOfCalculationWithFullSubjectToDebt and wageConfiscation and WageConfiscationState executive with objected ${False} and significationDate is 20 days before finalization date
    And I finalize the wages for the employee
    Then The settlement event should contain the debt information with the onHold flag set to ${True}


*** Keywords ***
I have created a company, an employee and a agreement
    ${wage_validation_end_date}=  Get Date  month=1  day=31
    ${c}=  Create Base Setup    client=${client}  prefix=tst   wage_validation_end_date=${wage_validation_end_date}
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable    ${start_date}   ${c}[2]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty
    Set Suite Variable  ${wage_validation_end_date}  ${wage_validation_end_date}

I create a debt for the person with ${mannerOfCalculation} and juridicalProcedure ${juridicalProcedure}
    ${startDate}=  Get Date  month=1  day=1
    ${debt_ess_reference}=  Random Reference  prefix=tstd
    ${debt}=  Create Debt For Person  client=${client}  person_ess_reference=${result}[person][person_ess_reference]
    ...    debt_ess_reference=${debt_ess_reference}
    ...    mannerOfCalculation=${mannerOfCalculation}
    ...    juridicalProcedure=${juridicalProcedure}  startDate=${startDate} 
    Log Dictionary  ${debt}

I create a debt for the person with ${mannerOfCalculation} and juridicalProcedure ${juridicalProcedure} with objected ${objected}
    ${startDate}=  Get Date  month=1  day=1
    ${debt_ess_reference}=  Random Reference  prefix=tstd
    ${debt}=  Create Debt For Person  client=${client}  person_ess_reference=${result}[person][person_ess_reference]
    ...    debt_ess_reference=${debt_ess_reference}
    ...    mannerOfCalculation=${mannerOfCalculation}
    ...    juridicalProcedure=${juridicalProcedure}  startDate=${startDate} 
    ...    objected=${objected}
    Log Dictionary  ${debt}

I create a debt for the person with ${mannerOfCalculation} and ${juridicalProcedure} and WageConfiscationState ${wageConfiscationState} with objected ${objected}
    ${startDate}=  Get Date  month=1  day=1
    ${debt_ess_reference}=  Random Reference  prefix=tstd
    ${debt}=  Create Debt For Person  client=${client}  person_ess_reference=${result}[person][person_ess_reference]
    ...    debt_ess_reference=${debt_ess_reference}
    ...    mannerOfCalculation=${mannerOfCalculation}
    ...    juridicalProcedure=${juridicalProcedure}  startDate=${startDate}
    ...    wageConfiscationState=${wageConfiscationState}
    ...    objected=${objected}
    Log Dictionary  ${debt}

I create a debt for the person with ${mannerOfCalculation} and ${juridicalProcedure} and WageConfiscationState ${wageConfiscationState} with objected ${objected} and significationDate is ${significationDate} days before finalization date
    ${signDate}=  Subtract Days  ${wage_validation_end_date}  ${significationDate}
    ${startDate}=  Get Date  month=1  day=1
    ${debt_ess_reference}=  Random Reference  prefix=tstd
    ${debt}=  Create Debt For Person  client=${client}  person_ess_reference=${result}[person][person_ess_reference]
    ...    debt_ess_reference=${debt_ess_reference}
    ...    mannerOfCalculation=${mannerOfCalculation}
    ...    juridicalProcedure=${juridicalProcedure}  startDate=${startDate}
    ...    wageConfiscationState=${wageConfiscationState}    
    ...    significationDate=${signDate}
    ...    objected=${objected}
    Log Dictionary  ${debt}

I finalize the wages for the employee
    ${wage_period_end_date}=    Get Date   month=1   day=31
    ${r}=  Complete Wage Calculation   factory=${factory}  setup=${result}   end_date=${wage_period_end_date}   start_date=${start_date}
    Should Not Be Empty   ${r}   msg='Wage finalization failed'
    Log Dictionary   ${r}
    Set Suite Variable   ${event_result}   ${r}
    ${r1}=  Get Wage Calculation Details   factory=${factory}   calculation_id=${event_result}[periods_processed][0][wageCalculationId]
    Log Dictionary  ${r1}
    Set Suite Variable  ${wage_result}  ${r1}

The settlement event should contain the debt information with the onHold flag set to ${flag_value}
    ${settlement_events}=  Get Settlement Events For Person   client=${client}    
    ...    person_ess_ref=${result}[person][person_ess_reference]
    Should Not Be Empty   ${settlement_events}   msg='The settlement events for the person should not be empty'
    Log List  ${settlement_events}
    ${check}=  Check Event Contains Flag  ${settlement_events}  ${flag_value}
    Should Be True  ${check}   msg='The settlement events should contain the debt information with the onHold flag set to ${flag_value}'