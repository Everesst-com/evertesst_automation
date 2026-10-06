*** Settings ***
Documentation     Basic tests for wage calculation for different employee types.
Resource   tests/resources/wages.resource
Library    ExceptionTracebackListener.py   ${report_created}   ERROR

*** Variables ***
${result}
${report_created} 
${client}
${wage_result}

*** test cases ***
Verify that the wages calculation for Basic White Collar Employee with Company Car is happening
    [Documentation]    Verify that the calculation for a basic white collar employee with a company car is happening.
    [Tags]  C_5332   WhiteCollar   Regression  CompanyCar
    Given I have created a company, an employee and an agreement with a company car
    When The calculation is done
    Then The calculation results should contain values
    And The result should contain the correct elements

Verify that the wages calculation for Basic blue Collar Employee without Company Car is happening
    [Documentation]    Verify that the calculation for a basic blue collar employee without a company car is happening.
    [Tags]    C_5333   BlueCollar   Regression
    Given I have created a company, an employee and a blue collar agreement without a company car
    When The calculation is done
    Then The calculation results should contain values
    And The result should contain the correct elements

Verify that the wages calculation for a student white collar is happening
    [Documentation]    Verify that the calculation for a student white collar employee is happening.
    [Tags]   C_5779   Student  WhiteCollar   Regression
    Given I have created a company, an employee and an agreement for a student employee
    When The calculation is done
    Then The calculation results should contain values
    And The result should contain the correct elements

Verify that the wages calculation for a student blue collar is happening
    [Documentation]    Verify that the calculation for a student blue collar employee is happening.
    [Tags]    C_5780   Student   BlueCollar   Regression
    Given I have created a company, an employee and an agreement for a blue collar student employee
    When The calculation is done
    Then The calculation results should contain values
    And The result should contain the correct elements

Verify that the wages calculation for a Managing Director with Company Car is happening
    [Documentation]    Verify that the calculation for a managing director with a company car is happening.
    [Tags]    C_5781   ManagingDirector   Regression
    Given I have created a company, an employee and an agreement for a managing director with a company car
    When The calculation is done
    Then The calculation results should contain values
    And The result should contain the correct elements for a managing director

Verify that the wages calculation for a white collar employee with wage scale is happening
    [Documentation]    Verify that the calculation for a white collar employee with wage scale is happening.
    [Tags]    C_5782   WhiteCollar    WageScale   Regression
    Given I have created a company, an employee and an agreement with a wage scale
    When The calculation is done
    Then The calculation results should contain values
    And The result should contain the correct elements

Verify that the wages calculation for a Flexi contract employee is happening
    [Documentation]    Verify that the calculation for a flexi contract employee is happening.
    [Tags]    C_5783   Flexi   Regression
    Given I have created a company, an employee and a flexi agreement
    When The calculation is done
    Then The calculation results should contain values
    And The result should contain the correct elements for flexi contract

Verify that the wage calculation for the Joint committee 341 is happening
    [Documentation]    Verify that the wage calculation for the Joint committee 341 is happening.
    [Tags]  C_7244  JC341  WhiteCollar  Regression
    Given I have created a company, an employee and an agreement for the Joint committee 341
    When The calculation is done
    Then The calculation results should contain values

Verify that the wage calculation for the Joint committee 336 is happening
    [Documentation]    Verify that the wage calculation for the Joint committee 336 is happening.
    [Tags]  C_7245  JC336  WhiteCollar  Regression
    Given I have created a company, an employee and an agreement for the Joint committee 336
    When The calculation is done
    Then The calculation results should contain values

Verify that the wage calculation for the Joint committee 315 is happening
    Skip  msg="Joint committee 315 is currently not implemented in the wage calculator"
    [Documentation]    Verify that the wage calculation for the Joint committee 315 is happening.
    [Tags]  C_7246  JC315  WhiteCollar
    Given I have created a company, an employee and an agreement for the Joint committee 315
    When The calculation is done
    Then The calculation results should contain values

Verify that the wage calculation for the Joint committee 313 is happening
    [Documentation]    Verify that the wage calculation for the Joint committee 313 is happening.
    [Tags]  C_7247  JC313  WhiteCollar  Regression
    Given I have created a company, an employee and an agreement for the Joint committee 313
    When The calculation is done
    Then The calculation results should contain values
    And The result should contain the correct elements

Verify that the wage calculation for the Joint Committee 307 is happening
    [Documentation]    Verify that the wage calculation for the Joint committee 307 is happening.
    [Tags]  C_7248  JC307  WhiteCollar  Regression
    Given I have created a company, an employee and an agreement for the Joint committee 307
    When The calculation is done
    Then The calculation results should contain values
    And The result should contain the correct elements

Verify that the wage calculation for the Joint Committee 307 and Blue Collar employees is happening
    [Documentation]    Verify that the wage calculation for the Joint committee 307 is happening.
    [Tags]  C_9315  JC307  BlueCollar  Regression
    Given I have created a company, an employee and an agreement for blue collar and the Joint committee 307
    When The calculation is done
    Then The calculation results should contain values
    And The result should contain the correct elements

Verify that the wage calculation for the Joint Committee 306 is happening
    [Documentation]    Verify that the wage calculation for the Joint committee 306 is happening.
    [Tags]  C_9094  JC306  WhiteCollar  Regression
    Given I have created a company, an employee and an agreement for the Joint committee 306
    When The calculation is done
    Then The calculation results should contain values

Verify that the wage calculation for the Joint Committee 306 and Blue Collar employees is happening
    [Documentation]    Verify that the wage calculation for the Joint committee 306 is happening.
    [Tags]  C_9119  JC306  BlueCollar
    Given I have created a company, an employee and an agreement for blue collar and the Joint committee 306
    When The calculation is done
    Then The calculation results should contain values

Verify that the wage calculation for the Joint Committee 306 and Flexi contract is happening
    [Documentation]    Verify that the wage calculation for the Joint committee 306 and Flexi contract is happening.
    [Tags]  C_9122  JC306  Flexi
    Given I have created a company, an employee and an agreement for a Flexi contract with Join committee 306
    When The calculation is done
    Then The calculation results should contain values

Verify that the wage calculation for the Joint Committee 310 is happening
    [Documentation]    Verify that the wage calculation for the Joint committee 310 is happening.
    [Tags]  C_9123  JC310  WhiteCollar  Regression
    Given I have created a company, an employee and an agreement for the Joint committee 310
    When The calculation is done
    Then The calculation results should contain values

Verify that the wage calculation for the Joint Committee 310 and Blue Collar employees is happening
    [Documentation]    Verify that the wage calculation for the Joint committee 310 is happening.
    [Tags]  C_9124  JC310  BlueCollar
    Given I have created a company, an employee and an agreement for blue collar and the Joint committee 310
    When The calculation is done
    Then The calculation results should contain values

Verify that the wage calculation for the Joint Committee 310 and Flexi contract is happening
    [Documentation]    Verify that the wage calculation for the Joint committee 310 and Flexi contract is happening.
    [Tags]  C_9125  JC310  Flexi
    Given I have created a company, an employee and an agreement for a Flexi contract with Join committee 310
    When The calculation is done
    Then The calculation results should contain values

Verify that the wage calculation for the Joint Commitee 100 is happening
    [Documentation]  Verify that the wage calculation for the JC 100 is happening
    [Tags]   C_13246  JC100  WhiteCollar  Regression
    Given I have created a company, an employee and an agreement for the Joint committee 100
    When The calculation is done
    Then The calculation results should contain values
    And The result should contain the correct elements

Verify that the wage calculation for a student in Joint Commitee 100 is happening
    [Documentation]  Verify that the wage calculation for a student with JC100 is still happening
    [Tags]  C_13511  JC100  WhiteCollar  Student  Regression
    Given I have created a company, an employee and a student agreement for the Joint committee 100
    When The calculation is done
    Then The calculation results should contain values
    And The result should contain the correct elements

Verify that the wage calculaton for a blue collar student in Joint commutee 100 is happening
    [Documentation]  Verify that the wage calculation for a blue collar student with JC100 is still happening
    [Tags]  C_13512  JC100  BlueCollar  Student  Regression
    Given I have created a company, an employee and a student agreement with blue collar for the Joint committee 100
    When The calculation is done
    Then The calculation results should contain values
    And The result should contain the correct elements

I can create a new agreement after the previous the wage calculation is happening correctly
    [Documentation]
    [Tags]  WhiteCollar  MultipleAgreements  C_13246
    Given I create a company, an employee and a white collar contract for that employee 
    When I create a new agreement for the same employee and company
    And I wait for the wage calculation
    Then the calculation contains values for the new employment

Verify that the wage calculation for an IBO agreement is happening
    [Documentation]    Verify that the wage calculation for an IBO agreement is happening.
    [Tags]  IBO  C_12454  Regression
    Given I have created a company, an employee with an IBO agreement
    When The calculation is done
    Then The calculation results should contain values

*** Keywords ***
I have created a company, an employee and an agreement with a company car
    ${random_car_reference}=    Random Car Reference
    ${wage_validation_end_date}=  Get Date  month=1  day=31
    ${c}=    Create Base Setup  client=${client}  prefix=tst  
    ...    with_company_car=True  company_car_ess_reference=${random_car_reference}  
    ...    fuel_type=ELECTRIC  wage_validation_end_date=${wage_validation_end_date}
    Set Test Variable    ${result}   ${c}[1]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[person][person_id]
    Should Not Be Empty  ${result}[company][company_id]
    Should Not Be Empty  ${result}[agreement][agreement_id]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty

I have created a company, an employee and a blue collar agreement without a company car
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=tst
    ...    nature_of_work=BLUE_COLLAR
    ...    company_end_date=${EMPTY}
    Set Test Variable    ${result}   ${c}[1]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[person][person_id]
    Should Not Be Empty  ${result}[company][company_id]
    Should Not Be Empty  ${result}[agreement][agreement_id]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty

I have created a company, an employee and an agreement for a student employee
    ${start_date}  Get Date  month=7  day=1
    ${end_date}    Get Date  month=7  day=31
    ${company_start_date}=    Get Date  month=1  day=1
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=wstst    
    ...    start_date=${start_date}
    ...    end_date=${end_date}   
    ...    wage_validation_end_date=${end_date}
    ...    company_start_date=${company_start_date}    
    ...    company_end_date=${EMPTY}  is_student=True
    Set Test Variable    ${result}   ${c}[1]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[person][person_id]
    Should Not Be Empty  ${result}[company][company_id]
    Should Not Be Empty  ${result}[agreement][agreement_id]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty
    
I have created a company, an employee and an agreement for a blue collar student employee
    ${start_date}  Get Date  month=7  day=1
    ${end_date}    Get Date  month=7  day=31
    ${company_start_date}=    Get Date  month=1  day=1
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=bstst    
    ...    start_date=${start_date}
    ...    end_date=${end_date}
    ...    wage_validation_end_date=${end_date}    
    ...    company_start_date=${company_start_date}    
    ...    company_end_date=${EMPTY}
    ...    nature_of_work=BLUE_COLLAR
    ...    is_student=True
    Set Test Variable    ${result}   ${c}[1]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[person][person_id]
    Should Not Be Empty  ${result}[company][company_id]
    Should Not Be Empty  ${result}[agreement][agreement_id]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty

I have created a company, an employee and an agreement for a managing director with a company car
    ${random_car_reference}=    Random Car Reference
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=mdtst   
    ...    agreement_type=managing_director
    ...    with_company_car=True   
    ...    company_car_ess_reference=${random_car_reference}
    ...    fuel_type=DIESEL
    Set Test Variable    ${result}   ${c}[1]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[person][person_id]
    Should Not Be Empty  ${result}[company][company_id]
    Should Not Be Empty  ${result}[agreement][agreement_id]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty

I have created a company, an employee and an agreement with a wage scale
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=tst
    ...    wage_category_name=D
    Set Test Variable    ${result}   ${c}[1]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[person][person_id]
    Should Not Be Empty  ${result}[company][company_id]
    Should Not Be Empty  ${result}[agreement][agreement_id]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty

I create a company, an employee and a white collar contract for that employee
    ${start_date}=  Get Date  day=1  month=1
    ${end_date}=  Get Date  day=31  month=5
    ${wage_validation_end_date}=  Get Date  day=31  month=1
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=evt
    ...    start_date=${start_date}
    ...    end_date=${end_date}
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

I have created a company, an employee and a flexi agreement
    ${start_date}  Get Date  month=1  day=1
    ${end_date}    Get Date  month=3  day=31
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=flxtst  
    ...    start_date=${start_date}
    ...    end_date=${end_date}
    ...    wage_validation_end_date=${end_date}
    ...    company_end_date=${EMPTY}  is_flexi=True
    Set Test Variable    ${result}   ${c}[1]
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
    Should Not Be Empty  ${result}[wage_validation][results]  msg=The wage validation results should not be empty

I have created a company, an employee and an agreement for the Joint committee ${joint_committee}
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=tst
    ...    joint_committee=${joint_committee}
    Set Test Variable    ${result}   ${c}[1]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[person][person_id]
    Should Not Be Empty  ${result}[company][company_id]
    Should Not Be Empty  ${result}[agreement][agreement_id]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty

I have created a company, an employee and a student agreement for the Joint committee ${joint_committee}
    ${start_date}  Get Date  month=7  day=1
    ${end_date}    Get Date  month=7  day=31
    ${wage_validation_end_date}=  Get Date  day=31  month=7
    ${company_start_date}=    Get Date  month=1  day=1
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=stst
    ...    start_date=${start_date}
    ...    end_date=${end_date}
    ...    company_start_date=${company_start_date}
    ...    nature_of_work=BLUE_COLLAR
    ...    joint_committee=${joint_committee}
    ...    company_end_date=${EMPTY}
    ...    is_student=True
    ...    wage_validation_end_date=${wage_validation_end_date}
    Set Test Variable    ${result}   ${c}[1]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[person][person_id]
    Should Not Be Empty  ${result}[company][company_id]
    Should Not Be Empty  ${result}[agreement][agreement_id]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty

I have created a company, an employee and a student agreement with blue collar for the Joint committee ${joint_committee}
    ${start_date}  Get Date  month=7  day=1
    ${end_date}    Get Date  month=7  day=31
    ${company_start_date}=    Get Date  month=1  day=1
    ${wage_validation_end_date}=  Get Date  day=31  month=7
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=stst
    ...    start_date=${start_date}
    ...    end_date=${end_date}
    ...    company_start_date=${company_start_date}
    ...    joint_committee=${joint_committee}
    ...    company_end_date=${EMPTY}
    ...    is_student=True
    ...    wage_validation_end_date=${wage_validation_end_date}
    Set Test Variable    ${result}   ${c}[1]
    Set Test Variable    ${factory}   ${c}[0]
    Set Test Variable    ${start_date}   ${c}[2]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[person][person_id]
    Should Not Be Empty  ${result}[company][company_id]
    Should Not Be Empty  ${result}[agreement][agreement_id]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty

I have created a company, an employee and an agreement for blue collar and the Joint committee ${joint_committee}
    ${c}=   Create Base Setup  client=${client}  prefix=tst   joint_committee=${joint_committee}    nature_of_work=BLUE_COLLAR  company_end_date=${EMPTY}
    Set Test Variable    ${result}   ${c}[1]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]
    Should Not Be Empty  ${result}[person][person_id]
    Should Not Be Empty  ${result}[company][company_id]
    Should Not Be Empty  ${result}[agreement][agreement_id]
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty

I have created a company, an employee and an agreement for a Flexi contract with Join committee ${joint_committee}
    ${start_date}  Get Date  month=1  day=1
    ${end_date}    Get Date  month=3  day=31
    ${c}=   Create Base Setup  client=${client}  prefix=flxtst  
    ...    start_date=${start_date}  end_date=${end_date}
    ...    wage_validation_end_date=${end_date}  company_end_date=${EMPTY}  is_flexi=True  joint_committee=${joint_committee}
    Set Test Variable    ${result}   ${c}[1]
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
    Should Not Be Empty  ${result}[wage_validation][results]  msg=The wage validation results should not be empty

I have created a company, an employee with an IBO agreement
    ${start_date}  Get Date  month=1  day=1
    ${end_date}    Get Date  month=3  day=31
    ${c}=   Create Base Setup
    ...    client=${client}
    ...    prefix=flxtst  
    ...    start_date=${start_date}
    ...    end_date=${end_date}
    ...    wage_validation_end_date=${end_date}
    ...    company_end_date=${EMPTY}
    ...    agreement_type=IBO
    Set Test Variable    ${result}   ${c}[1]
    Log Dictionary  ${result}[wage_validation]
    Log Dictionary  ${result}[company]
    Log Dictionary  ${result}[person]
    Log Dictionary  ${result}[agreement]
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]

I create a new agreement for the same employee and company
    ${start_date}=  Get Date  day=2  month=6
    ${wage_period_end_date}=  Get Date   day=31  month=7
    ${result}=  Start New Agreement
    ...    factory=${factory}
    ...    agreement_ess_ref=${result}[agreement][agreement_ess_reference]
    ...    start_date=${start_date}
    Log Dictionary  ${result}
    Set Test Variable  ${wage_period_end_date}  ${wage_period_end_date}

The calculation results should contain values
    Log Dictionary  ${result}[wage_validation][details][0]
    Set Test Variable   ${wage_result}   ${result}[wage_validation][details][0]
    Should Not Be Empty   ${result}[wage_validation][results]

The result should contain the correct elements
    Should Not Be Empty  ${wage_result}[companyContributionsForPerson]
    Should Not Be Empty  ${wage_result}[companySocialSecurityContributionsAndDeductionsForGovernment]
    Should Not Be Empty  ${wage_result}[grossTotal]
    Should Not Be Empty  ${wage_result}[netCalculatedAmount]
    Should Not Be Empty  ${wage_result}[taxableAmount]

The result should contain the correct elements for flexi contract
    Should Not Be Empty  ${wage_result}[companySocialSecurityContributionsAndDeductionsForGovernment]
    Should Not Be Empty  ${wage_result}[grossTotal]
    Should Not Be Empty  ${wage_result}[netCalculatedAmount]
    Should Not Be Empty  ${wage_result}[taxableAmount]

The result should contain the correct elements for a managing director
    Should Not Be Empty  ${wage_result}[companyContributionsForPerson]
    Should Not Be Empty  ${wage_result}[companySocialSecurityContributionsAndDeductionsForGovernment]
    Should Not Be Empty  ${wage_result}[netCalculatedAmount]
    Should Not Be Empty  ${wage_result}[taxableAmount]

the calculation contains values for the new employment
    Log List  ${wage_results}
    ${length}=  Get Length  ${wage_results}
    Should Be True  ${length}>0   msg="No wage calculation found"