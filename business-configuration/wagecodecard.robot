*** Settings ***
Documentation    This suite tests the edit capability of the "Looncodekaart" for different roles.
Library          Browser
Resource         login.resource

*** Variables ***
${ENV}

*** Test Cases ***
#Deze test nog niet zoals het hoort, we gaan ipv de looncode te wijzigen de omschrijving aanpassen om zo de mogelijkheid tot wijzigingen doorvoeren getest wordt

Verify that OPERATOR can edit wage code description
    [Teardown]    I reset wage code description to original
    Given Login As Role    ${ENV}    OPERATOR
    When I navigate to the wage code card
    And I search for company uitest
    And I edit the description of kosten elektr laden to Test

Verify that CONFIGURATOR cannot edit wage code
    Given Login As Role    ${ENV}    CONFIGURATOR
    When I navigate to the wage code card
    And I search for company uitest
    Then The edit button is not visible

Verify that PAYROLL_OFFICER cannot edit wage code
    Given Login As Role    ${ENV}    PAYROLL_OFFICER
    When I navigate to the wage code card
    And I search for company uitest
    Then The edit button is not visible

*** Keywords ***
I navigate to the wage code card
    Click    role=link[name="Looncodekaart"]
    Wait For Elements State    [data-testid="company-search-input"]    visible    timeout=10s

I search for company uitest
    Click    [data-testid="company-search-input"]
    Fill Text    [data-testid="company-search-input"]    uit
    Wait For Elements State    text=uitest    visible    timeout=5s
    Click    text=uitest
    Wait For Elements State    [data-testid="submit-update-deviate-button"]    visible    timeout=10s
    Click    [data-testid="submit-update-deviate-button"]
    Wait For Elements State    role=cell[name="kosten elektr. laden"] >> [placeholder="description_NL"]    visible    timeout=10s

I change wage code
    [Arguments]    ${from}    ${to}
    Keyboard Key    press    Control+f
    Wait For Elements State    role=cell[name="${from}"]    visible    timeout=10s
    Click    role=cell[name="${from}"]
    Wait For Elements State    role=cell[name="${from}"] >> input    visible    timeout=5s
    Fill Text    role=cell[name="${from}"] >> input    ${to}
    Click    [data-testid="submit-save-button"]
    Wait For Elements State    [data-testid="confirmation-dialog-confirm-button"]    visible    timeout=5s
    Click    [data-testid="confirmation-dialog-confirm-button"]

I edit wage code 4211 to 9696
    I change wage code    4211    9696

I reset wage code 9696 to 4211
    Login As Role    ${ENV}    OPERATOR
    I navigate to the wage code card
    I search for company uitest
    I change wage code    9696    4211

The edit button is not visible
    ${visible}=    Run Keyword And Return Status
    ...    Wait For Elements State    [data-testid="submit-update-deviate-button"]    visible    timeout=3s
    Should Be Equal    ${visible}    ${FALSE}

I edit the description of kosten elektr laden to Test
    Click    role=cell[name="kosten elektr. laden"] >> [placeholder="description_NL"]    clickCount=3
    Fill Text    role=cell[name="kosten elektr. laden"] >> [placeholder="description_NL"]    test
    Click    [data-testid="submit-save-button"]
    Wait For Elements State    [data-testid="confirmation-dialog-confirm-button"]    visible    timeout=10s
    Click    [data-testid="confirmation-dialog-confirm-button"]

I reset wage code description to original
    Login As Role    ${ENV}    OPERATOR
    I navigate to the wage code card
    I search for company uitest
    Wait For Elements State    role=cell[name="Test"] >> [placeholder="description_NL"]    visible    timeout=10s
    Click    role=cell[name="Test"] >> [placeholder="description_NL"]    clickCount=3
    Fill Text    role=cell[name="Test"] >> [placeholder="description_NL"]    kosten elektr. laden
    Click    [data-testid="submit-save-button"]
    Wait For Elements State    [data-testid="confirmation-dialog-confirm-button"]    visible    timeout=5s
    Click    [data-testid="confirmation-dialog-confirm-button"]
