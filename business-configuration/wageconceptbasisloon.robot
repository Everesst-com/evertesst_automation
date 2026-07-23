*** Settings ***
Library          Browser
Resource         login.resource
Resource         company_and_agreement.resource
Resource         CommonAction.robot
Suite Setup      I create a company and an agreement

*** Variables ***
${ENV}
${afwijken_button}

*** Test Cases ***
Search Basisloon in Loonbegrip as dev1 on TST and verify Afwijken is unavailable
    [Documentation]    Open Business Configuration UI on TST with credentials dev1, search Basisloon with Paritair comité 200 and a werkgever, then verify Afwijken cannot be pressed
    [Tags]    UI
    Given Login in as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Basisloon
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    Then Afwijken should not be clickable

*** Keywords ***

I open the Loonbegrip tab
    Click    role=link[name="Loonbegrip"]
    Wait For Elements State    [data-testid="wage-concept-name-search-input"]    visible    timeout=10s

Afwijken should not be clickable
    ${visible}=    Run Keyword And Return Status
    ...    Wait For Elements State    [data-testid="wage-concept-edit-deviate-button"]    disabled    timeout=5s
    Should Be True    ${visible}    msg=Afwijken button should not be clickable for Basisloon
