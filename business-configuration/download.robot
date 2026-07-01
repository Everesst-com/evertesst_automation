*** Settings ***
Documentation    This suite tests the download functionality for different roles.
Library          Browser
Resource         login.resource

*** Variables ***
${ENV}

#agreement id niet meer hardcoded maken

*** Test Cases ***
Verify that CONFIGURATOR can download Basisloon
    Given Login As Role    ${ENV}    CONFIGURATOR
    When I navigate to the download page
    And I select the wage element Basisloon
    And I fill in the agreement id    f662adf9-a5e1-4a7a-9b3e-21b35b762e03 
    Then I can download the active configurations

Verify that PAYROLL_OFFICER can download Basisloon
    Given Login As Role    ${ENV}    PAYROLL_OFFICER
    When I navigate to the download page
    And I select the wage element Basisloon
    And I fill in the agreement id    f662adf9-a5e1-4a7a-9b3e-21b35b762e03
    Then I can download the active configurations

Verify that OPERATOR can download Basisloon
    Given Login As Role    ${ENV}    OPERATOR
    When I navigate to the download page
    And I select the wage element Basisloon
    And I fill in the agreement id    f662adf9-a5e1-4a7a-9b3e-21b35b762e03
    Then I can download the active configurations

*** Keywords ***
I navigate to the download page
    Click    role=link[name="Download"]
    Wait For Elements State    [data-testid="get-active-configurations-button"]    visible    timeout=10s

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


