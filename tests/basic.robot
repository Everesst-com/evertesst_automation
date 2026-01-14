*** Settings ***
Library    resources/utils/date_helpers.py
Library    resources/test_helpers.py
Library    robot_client.py
Library    Collections


*** Variables ***
${result}
${client}
${company}

*** test cases ***
Ferify that the wages calculation for Basic White Collar Employee with Company Car is happening
    [Documentation]    Verify that the calculation for a basic white collar employee with a company car is happening.
    [Tags]    WhiteCollar
    Given I have created a company, a white collar employee with a company car
    When The calculation is done
    Then The calculation results should contain values

Ferify that the wages calculation for Basic White Collar Employee without Company Car is happening
    [Documentation]    Verify that the calculation for a basic white collar employee without a company car is happening.
    [Tags]    WhiteCollar
    Given I have created a company, a white collar employee without a company car
    When The calculation is done
    Then The calculation results should contain values

*** Keywords ***
I have created a company, a white collar employee with a company car
    ${random_car_reference}=    Random Car Reference
    ${c}=    Create Base Setup  client=${client}  prefix=tst   with_company_car=True   company_car_ess_reference=${random_car_reference}   fuel_type=ELECTRIC
    Set Suite Variable    ${company}   ${c}[1]
    Log Dictionary  ${company}[company]
    

The calculation is done
    Should Not Be Empty   ${company}[wage_validation]
    Log Dictionary  ${company}[person]

The calculation results should contain values
    Log Dictionary  ${company}[wage_validation]
    Should Not Be Empty   ${company}[wage_validation][results]

I have created a company, a white collar employee without a company car
    ${c}=    Create Base Setup  client=${client}  prefix=tst   nature_of_work=BLUE_COLLAR
    Set Suite Variable    ${company}   ${c}[1]
    Log Dictionary  ${company}[company]