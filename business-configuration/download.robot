*** Settings ***
Documentation    This suite tests the download functionality for different roles.
Library          Browser
Resource         login.resource

*** Variables ***
${ENV}

*** Test Cases ***
Verify that CONFIGURATOR can download Basisloon
    Given Login As Role    ${ENV}    CONFIGURATOR
    When I navigate to the download page
    And I select the wage element Basisloon
    Then I can download the active configurations


*** Keywords ***
I navigate to the download page
    Click    role=link[name="Download"]

I select the wage element Basisloon
    Click    div:has-text("Selecteer...") >> nth=5
    Wait For Elements State    role=option[name="Basisloon"]    visible    timeout=5s
    Click    role=option[name="Basisloon"]

I can download the active configurations
    ${download}=    Download    [data-testid="get-active-configurations-button"]
    Should Not Be Empty    ${download}