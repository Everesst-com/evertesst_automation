*** Settings ***
Documentation    This suite tests the edit capability of the "Looncodekaart" for different roles.
Suite Setup      I create a company and an agreement
Library          Browser
Resource         login.resource    
Resource         company_and_agreement.resource
Library          ExceptionTracebackListener.py   ${report_created}   ERROR  ${ui_tests}

Test Teardown    Test evidence  ${TEST_NAME}

*** Variables ***
${ENV}

*** Test Cases ***
Verify that OPERATOR can view wage code card
    [Tags]  UI  C_7794
    Given Login as Role    ${ENV}    OPERATOR
    When I navigate to the wage code card
    And I search for company ${result}[company][company_ess_reference]
    Then Wagecodes should be visible

Verify that OPERATOR can edit wage code description
    [Tags]  UI  C_7791
    Given Login as Role    ${ENV}    OPERATOR
    When I navigate to the wage code card
    And I search for company ${result}[company][company_ess_reference]
    And I edit the description of a wage code to test
    Then The changes are confirmed successfully

Verify that CONFIGURATOR cannot edit wage code
    [Tags]  UI  C_7790
    Given Login as Role    ${ENV}    CONFIGURATOR
    When I navigate to the wage code card
    And I search for company ${result}[company][company_ess_reference]
    Then The edit button is not visible

Verify CONFIGURATOR can view wage code card
    [Tags]  UI  C_7793
    Given Login as Role    ${ENV}    CONFIGURATOR
    When I navigate to the wage code card
    And I search for company ${result}[company][company_ess_reference]
    Then Wagecodes should be visible

Verify that PAYROLL_OFFICER cannot edit wage code
    [Tags]  UI  C_7789
    Given Login as Role    ${ENV}    PAYROLL_OFFICER
    When I navigate to the wage code card
    And I search for company ${result}[company][company_ess_reference]
    Then The edit button is not visible

Verify PAYROLL_OFFICER can view wage code card
    [Tags]  UI  C_7792
    Given Login as Role    ${ENV}    PAYROLL_OFFICER
    When I navigate to the wage code card
    And I search for company ${result}[company][company_ess_reference]
    Then Wagecodes should be visible

Verify that DEV can edit wage code description
    [Tags]  UI  C_11091
    Given Login as dev
    When I navigate to the wage code card
    And I search for company ${result}[company][company_ess_reference]
    And I edit the description of a wage code to test
    Then The changes are confirmed successfully

*** Keywords ***
I navigate to the wage code card
    Click    role=link[name="Looncodekaart"]
    Wait For Elements State    [data-testid="company-search-input"]    visible    timeout=10s
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]

I search for company ${company_ess_reference}
    Click    [data-testid="company-search-input"]
    Fill Text    [data-testid="company-search-input"]    ${company_ess_reference}
    Wait For Elements State    text=${company_ess_reference}    visible    timeout=5s
    Click    text=${company_ess_reference}

The changes are confirmed successfully
    Wait For Elements State    [data-testid="confirmation-dialog-confirm-button"]    visible    timeout=10s
    Sleep    300ms
    Click    [data-testid="confirmation-dialog-confirm-button"]

The edit button is not visible
    ${visible}=    Run Keyword And Return Status
    ...    Wait For Elements State    [data-testid="submit-update-deviate-button"]    visible    timeout=3s
    Should Be Equal    ${visible}    ${FALSE}

I edit the description of a wage code to test
    Click    [data-testid="submit-update-deviate-button"]
    ${input}=    Get Element    role=cell[name="Onkostenvergoed. - ernst.norm."] >> [placeholder="description_NL"] >> nth=0
    Click    ${input}
    Fill Text    ${input}    test
    Click    [data-testid="submit-save-button"]

Wagecodes should be visible
    Wait For Elements State    role=columnheader[name="Definitie"]    visible    timeout=5s
    Wait For Elements State    role=columnheader[name="Code"]    visible    timeout=5s
    Wait For Elements State    role=columnheader[name="Omschrijvingen"]    visible    timeout=5s
    Scroll To Element   role=columnheader[name="Omschrijvingen"]
