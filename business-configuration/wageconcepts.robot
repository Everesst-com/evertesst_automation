*** Settings ***
Suite Setup      I create a company and an agreement
Resource         login.resource
Resource         company_and_agreement.resource
Resource         CommonAction.robot
Library          ExceptionTracebackListener.py   ${report_created}   ERROR  ${ui_tests}

*** Variables ***
${ENV}

*** Test Cases ***
Verify that OPERATOR can view Wage concept "basisloon"
    [Tags]  UI  C_7800
    Given Login as Role    ${ENV}    OPERATOR
    When I navigate to the wage concept overview
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Basisloon
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    Then Wage concept search results should be visible
    And I take test evidence

Verify that OPERATOR can change Wage concepts on Joint Committee level
    [Tags]  UI  C_7788
    Given Login as Role    ${ENV}    OPERATOR
    When I navigate to the wage concept overview
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Transportvergoeding
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    And Wage concept search results should be visible
    Then I adjust the bicycle allowance
    And I take test evidence

Verify that CONFIGURATOR can view Wage concept "basisloon"
    [Tags]  UI  C_7799
    Given Login as Role    ${ENV}    CONFIGURATOR
    When I navigate to the wage concept overview
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Basisloon
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    Then Wage concept search results should be visible
    And I take test evidence

Verify that CONFIGURATOR can change Wage concepts on Joint Committee level
    [Tags]  UI  C_7787
    Given Login as Role    ${ENV}    CONFIGURATOR
    When I navigate to the wage concept overview
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Transportvergoeding
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    And Wage concept search results should be visible
    Then I adjust the bicycle allowance
    And I take test evidence

Verify that PAYROLL_OFFICER can view Wage concept "basisloon"
    [Tags]  UI  C_7798
    Given Login as Role    ${ENV}    PAYROLL_OFFICER
    When I navigate to the wage concept overview
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Basisloon
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    Then Wage concept search results should be visible
    And I take test evidence

Verify that PAYROLL_OFFICER cannot change Wage concepts on Joint Committee level
    [Tags]  UI  C_7786
    Given Login as Role    ${ENV}    PAYROLL_OFFICER
    When I navigate to the wage concept overview
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Transportvergoeding
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    And Wage concept search results should be visible
    Then The edit button is not visible
    And I take test evidence

*** Keywords ***
I navigate to the wage concept overview
    Click    role=link[name="Loonbegrip"]
    Wait For Elements State    [data-testid="wage-concept-name-search-input"]    visible    timeout=10s
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]

Wage concept search results should be visible
    Wait For Elements State    [data-testid="wage-concept-search-results-header"]    visible

I adjust the bicycle allowance
    Click    [data-testid="wage-concept-edit-deviate-button"]
    Click    [data-testid="transport-allowance-amount-per-km-input"]
    Fill Text    [data-testid="transport-allowance-amount-per-km-input"]    0.25
    Click    [data-testid="wage-concept-edit-submit-button"]
    Wait For Elements State    text=Aanpassing loonbegrip    visible

The edit button is not visible
    ${visible}=    Run Keyword And Return Status
    ...    Wait For Elements State    [data-testid="wage-concept-edit-deviate-button"]    visible    timeout=5s
    Should Be Equal    ${visible}    ${FALSE}

I take test evidence
    Test evidence  ${TEST_NAME}