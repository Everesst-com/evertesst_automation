*** Settings ***
Documentation   This tests will check all wage elements, impose them and check if the calculation contains the value
Resource  resources/wages.resource
Resource  resources/pulsar.resource
Library   libraries/wage_elements.py
Library   DataDriver  file=wage_elements_positive.csv  delimiter=;

Test Setup  Pulsar cleanup
Test Teardown  Close Pulsar Client  ${pulsar_client}

Test Template  I want to impose element

*** Variables ***
${client}
${element}
${agreement_type}
${method}
${code}


*** Test Cases ***
Impose ellement   ADDITIONAL_SUPPLEMENT_CHILD_ALLOWANCE  structural_agreement  WHITE_COLLAR  no_flag  right only

*** Keywords ***
I want to impose element 
    [Arguments]  ${element}  ${agreement_type}  ${nature_of_work}  ${flag}  ${method}
    Log  The element is: ${element} the argument type is ${agreement_type} the nature of work is: ${nature_of_work} and the method is ${method}
    IF  "${agreement_type}" == "structural_agreement"
        IF  "${flag}" == "no_flag"
            I create a company, an employee and a structural agreement  nature_of_work=${nature_of_work}
        ELSE IF  "${flag}" == "ArtWorker"
            I create a company, an employee and a structural agreement  nature_of_work=${nature_of_work}  nsso_worker_code=046
        ELSE IF  "${flag}" == "Student"
            I create a company, an employee and a structural agreement  nature_of_work=${nature_of_work}  student=${True}
        ELSE IF  "${flag}" == "SalesRep"
            I create a company, an employee and a structural agreement  nature_of_work=${nature_of_work}  sales_rep=${True}
        ELSE IF  "${flag}" == "Retired"
            I create a company, an employee and a structural agreement  nature_of_work=${nature_of_work}  retired=${True}
        END
    ELSE IF  "${agreement_type}" == "managing director"
        I create a company, an employee and an agreement for a managing director
    ELSE IF  "${agreement_type}" == "IBO"
        I create a company, an employee with an IBO agreement
    ELSE
        I create a company, an employee and a flexi agreement
    END
    IF  "${method}" == "right only"
        I impose ${element} using right only
    ELSE IF  "${method}" == "base amount"
        I impose ${element} using base amount 50
    ELSE IF  "${method}" == "Unit amount"
        I impose ${element} using units 5 and unit amount 10
    ELSE
        I impose ${element} using result 500
    END
    I recalculate the wage
    The pulsar WageCalculationCalculatedPublicEvent event should contain data with reference ${wage_calculation_id}
    The calculation should contain the code ${code}

I create a company, an employee and a structural agreement
    [Arguments]  ${nature_of_work}
    ...    ${student}=${False}
    ...    ${age_category}=${None}
    ...    ${sales_rep}=${False}
    ...    ${retired}=${False}
    ...    ${nsso_worker_code}=${None}

    ${wage_period_end_date}=  Get Date  month=1  day=31
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=tst
    ...    nature_of_work=${nature_of_work}
    ...    is_student=${student}
    ...    nsso_worker_code=${nsso_worker_code}
    ...    age_category=${age_category}
    ...    sales_representative=${sales_rep}
    ...    retired=${retired}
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
    Set Test Variable  ${wage_period_end_date}  ${wage_period_end_date}

I create a company, an employee and a flexi agreement
    ${start_date}  Get Date  month=1  day=1
    ${end_date}    Get Date  month=3  day=31
    ${wage_period_end_date}=  Get Date  month=1  day=31
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=flxtst  
    ...    start_date=${start_date}
    ...    end_date=${end_date}
    ...    wage_validation_end_date=${end_date}
    ...    company_end_date=${EMPTY}  is_flexi=True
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
    Should Not Be Empty  ${result}[wage_validation][results]  msg=The wage validation results should not be empty
    Set Test Variable  ${wage_period_end_date}  ${wage_period_end_date}

I create a company, an employee and an agreement for a managing director
    ${wage_period_end_date}=  Get Date  month=1  day=31
    ${c}=  Create Base Setup
    ...    client=${client}
    ...    prefix=mdtst   
    ...    agreement_type=managing_director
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
    Set Test Variable  ${wage_period_end_date}  ${wage_period_end_date}

I create a company, an employee with an IBO agreement
    ${wage_period_end_date}=  Get Date  month=1  day=31
    ${start_date}  Get Date  month=1  day=1
    ${end_date}    Get Date  month=3  day=31
    ${c}=   Create Base Setup
    ...    client=${client}
    ...    prefix=ivttst  
    ...    start_date=${start_date}
    ...    end_date=${end_date}
    ...    wage_validation_end_date=${end_date}
    ...    company_end_date=${EMPTY}
    ...    agreement_type=IBO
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
    Set Test Variable  ${wage_period_end_date}  ${wage_period_end_date}

I impose ${element} using right only
    ${code}=  wage_elements.Get Code For Definition  client=${client}  definition=${element}
    test_helpers.Add Wage Elements  factory=${factory}  agreement_ess_ref=${result}[agreement][agreement_ess_reference]  wage_element_code=${code}
    Set Test Variable  ${code}  ${code}

I impose ${element} using base amount ${base_amount}
    ${code}=  wage_elements.Get Code For Definition  client=${client}  definition=${element}
    test_helpers.Add Wage Elements
    ...    factory=${factory}
    ...    agreement_ess_ref=${result}[agreement][agreement_ess_reference]
    ...    wage_element_code=${code}
    ...    base_amount=${base_amount}
    Set Test Variable  ${code}  ${code}

I impose ${element} using units ${unit} and unit amount ${unit_amount}
    ${code}=  wage_elements.Get Code For Definition  client=${client}  definition=${element}
    test_helpers.Add Wage Elements
    ...    factory=${factory}
    ...    agreement_ess_ref=${result}[agreement][agreement_ess_reference]
    ...    wage_element_code=${code}
    ...    units=${unit}
    ...    unitAmount=${unit_amount}
    Set Test Variable  ${code}  ${code}

I impose ${element} using result ${result_amount}
    ${code}=  wage_elements.Get Code For Definition  client=${client}  definition=${element}
    test_helpers.Add Wage Elements
    ...    factory=${factory}
    ...    agreement_ess_ref=${result}[agreement][agreement_ess_reference]
    ...    wage_element_code=${code}
    ...    result=${result_amount}
    Set Test Variable  ${code}  ${code}

The calculation should contain the code ${code}
    Log List  ${events}
    ${length}=  Get Length  ${events}
    Should Be True  ${length} > 0    msg=The wage calculation results are empty.
    ${result}=  json_helpers.Find Object By Key Value  obj=${events}  target_key=code  target_value=${code}
    Should Not Be Empty  ${result}  msg=Unable to find the element with code ${code} in wage calculation