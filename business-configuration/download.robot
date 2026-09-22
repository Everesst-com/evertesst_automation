*** Settings ***
Documentation    This suite tests the download functionality for different roles.
Suite Setup      I create a company and an agreement
Resource         login.resource
Resource         company_and_agreement.resource
Library          ExceptionTracebackListener.py   ${report_created}   ERROR  ${ui_tests}

Test Teardown    Test evidence  ${TEST_NAME}

*** Variables ***
${ENV}

*** Test Cases ***
Verify that CONFIGURATOR can download Basisloon
    [Tags]  UI  C_11084
    Given Login as Role    ${ENV}    CONFIGURATOR
    When I navigate to the download page
    And I select the wage element Basisloon
    And I fill in the agreement id    ${result}[agreement][agreement_id]
    Then I can download the active configurations

Verify that PAYROLL_OFFICER can download Basisloon
    [Tags]  UI  C_11085
    Given Login as Role    ${ENV}    PAYROLL_OFFICER
    When I navigate to the download page
    And I select the wage element Basisloon
    And I fill in the agreement id    ${result}[agreement][agreement_id]
    Then I can download the active configurations

Verify that OPERATOR can download Basisloon
    [Tags]  UI  C_11086
    Given Login as Role    ${ENV}    OPERATOR
    When I navigate to the download page
    And I select the wage element Basisloon
    And I fill in the agreement id    ${result}[agreement][agreement_id]
    Then I can download the active configurations

*** Keywords ***
I navigate to the download page
    Click    role=link[name="Download"]
    Wait For Elements State    [data-testid="get-active-configurations-button"]    visible    timeout=10s
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]

I select the wage element Basisloon
    Click    div:has-text("Selecteer...") >> nth=5
    Wait For Elements State    text=Basisloon    visible    timeout=5s
    Click    text=Basisloon

I fill in the agreement id
    [Arguments]    ${agreement_id}
    Click    [data-testid="get-wage-concept-configuration-bundle-policies-by-agreement-id-input"]
    Fill Text    [data-testid="get-wage-concept-configuration-bundle-policies-by-agreement-id-input"]    ${agreement_id}

I can download the active configurations
    ${download}=    Download    [data-testid="get-wage-concept-configuration-bundle-policies-search-button"]
    Should Not Be Empty    ${download}


