*** Settings ***
Suite Setup      I create a company and an agreement
Resource         CommonAction.robot
Resource         login.resource
Resource         company_and_agreement.resource
Library          ExceptionTracebackListener.py   ${report_created}   ERROR  ${ui_tests}

Test Teardown    Test evidence  ${TEST_NAME}

*** Variables ***
${ENV}
${afwijken_button}
${seniority_field}

*** Test Cases ***
Verify Afwijken cannot save negative anciënniteit for Sectorale premie
    [Documentation]    Open Business Configuration UI on TST with credentials dev1 (user/password dev1),
    ...    search Sectorale premie with Paritair comité 100 and a werkgever, then verify Afwijken
    ...    cannot save when anciënniteit (Anciënniteitsvoorwaarde in dienst) is negative
    [Tags]    UI  C_6500
    Given Login as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Sectorale premie
    ...    joint_committee=100
    ...    company=${result}[company][company_ess_reference]
    Then I can press Afwijken
    When I click Afwijken and enter in anciënniteit -1
    Then I cannot save the changes

Verify Afwijken cannot save negative minimumanciënniteit for Sectorale premie
    [Documentation]    Open Business Configuration UI on TST with credentials dev1 (user/password dev1),
    ...    search Sectorale premie with Paritair comité 100 and a werkgever, then verify Afwijken cannot
    ...    save when minimumanciënniteit (Anciënniteitsvoorwaarde in dienst) is negative
    [Tags]    UI  C_11088
    Given Login as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Sectorale premie
    ...    joint_committee=100
    ...    company=${result}[company][company_ess_reference]
    Then I can press Afwijken
    When I click Afwijken and enter a negative minimumanciënniteit
    Then I cannot save the changes

Verify Afwijken cannot save zero minimumanciënniteit for Sectorale premie
    [Documentation]    Open Business Configuration UI on TST with credentials dev1 (user/password dev1),
    ...    search Sectorale premie with Paritair comité 100 and a werkgever, then verify Afwijken
    ...    cannot save when minimumanciënniteit (Anciënniteitsvoorwaarde in dienst) is zero
    [Tags]    UI  C_10505
    Given Login as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Sectorale premie
    ...    joint_committee=100
    ...    company=${result}[company][company_ess_reference]
    Then I can press Afwijken
    When I click Afwijken and enter a zero minimumanciënniteit
    Then I cannot save the changes

Verify I cannot save when there is a zero in Grenswaarde uit dienst for Sectorale premie
    [Documentation]    Open Business Configuration UI on TST with credentials dev1 (user/password dev1),
    ...    search Sectorale premie with Paritair comité 100 and a werkgever, then verify Afwijken
    ...    cannot save when Grenswaarde uit dienst is zero
    [Tags]    UI  PYP-6630  C_13130
    Given Login as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Sectorale premie
    ...    joint_committee=100
    ...    company=${result}[company][company_ess_reference]
    Then I can press Afwijken
    When I click Afwijken and enter in grenswaarden uit dienst 0
    Then I cannot save the changes

Verify I cannot save when there is a negative value in Grenswaarde uit dienst for Sectorale premie
    [Documentation]    Open Business Configuration UI on TST with credentials dev1 (user/password dev1),
    ...    search Sectorale premie with Paritair comité 100 and a werkgever, then verify Afwijken
    ...    cannot save when Grenswaarde uit dienst is a neagtive value
    [Tags]    UI  PYP-6630  C_13131
    Given Login as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Sectorale premie
    ...    joint_committee=100
    ...    company=${result}[company][company_ess_reference]
    Then I can press Afwijken
    When I click Afwijken and enter in grenswaarden uit dienst -1
    Then I cannot save the changes

Verify I cannot save when there is a zero in Grenswaarde in dienst for Sectorale premie
    [Documentation]    Open Business Configuration UI on TST with credentials dev1 (user/password dev1),
    ...    search Sectorale premie with Paritair comité 100 and a werkgever, then verify Afwijken
    ...    cannot save when Grenswaarde in dienst is zero
    [Tags]    UI  PYP-6630  C_13132
    Given Login as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Sectorale premie
    ...    joint_committee=100
    ...    company=${result}[company][company_ess_reference]
    Then I can press Afwijken
    When I click Afwijken and enter in grenswaarden in dienst 0
    Then I cannot save the changes

Verify I cannot save when there is a negative value in Grenswaarde in dienst for Sectorale premie
    [Documentation]    Open Business Configuration UI on TST with credentials dev1 (user/password dev1),
    ...    search Sectorale premie with Paritair comité 100 and a werkgever, then verify Afwijken
    ...    cannot save when Grenswaarde in dienst is a neagtive value
    [Tags]    UI  PYP-6630  C_13133
    Given Login as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Sectorale premie
    ...    joint_committee=100
    ...    company=${result}[company][company_ess_reference]
    Then I can press Afwijken
    When I click Afwijken and enter in grenswaarden in dienst -1
    Then I cannot save the changes

Verify I can not save when there is no basic amount set for Sectorale premie
    [Tags]    UI  PYP-6630  C_13134
    Given Login as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Sectorale premie
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    Then I can press Afwijken
    When I click Afwijken and enter in Basis bedrag ${EMPTY}
    Then I cannot save the changes

Verify I can not save when there is a negative basic amount set for Sectorale premie
    [Tags]    UI  PYP-6630  C_13135
    Given Login as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Sectorale premie
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    Then I can press Afwijken
    When I click Afwijken and enter in Basis bedrag -1
    Then I cannot save the changes

Verify I can not save when there is a zero basic amount set for Sectorale premie
    [Tags]    UI  PYP-6630  C_13136
    Given Login as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Sectorale premie
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    Then I can press Afwijken
    When I click Afwijken and enter in Basis bedrag 0
    Then I cannot save the changes

Verify you can find performance element LEAVE_COMPELLING_REASONS in the list of performance elements for Sectorale premie under 'niet gelijkgesteld'
    [Documentation]    Open Business Configuration UI on TST with credentials dev1 (user/password dev1),
    ...    search Sectorale premie with Paritair comité 313, then verify you can find performance element
    ...    LEAVE_COMPELLING_REASONS in the list of performance elements for Sectorale premie under 'niet gelijkgesteld'
    [Tags]    UI  C_10494
    Given Login as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Sectorale premie
    ...    joint_committee=313
    ...    company=${result}[company][company_ess_reference]
    and I click on first period available
    Then I can find performance element LEAVE_COMPELLING_REASONS in the list of performance elements for Sectorale premie under 'Ongelimiteerd gelijkgesteld'

*** Keywords ***
I open the Loonbegrip tab
    Click    role=link[name="Loonbegrip"]
    Wait For Elements State    [data-testid="wage-concept-name-search-input"]    visible    timeout=10s
    Capture Created Data    company   ${result}[company]
    Capture Created Data    person   ${result}[person]
    Capture Created Data    agreement   ${result}[agreement]

I can press Afwijken
    ${afwijken_button}=    Get Element By Role    button    name=Afwijken
    Wait For Elements State    ${afwijken_button}    visible    timeout=10s
    Set Test Variable    ${afwijken_button}    ${afwijken_button}

I click Afwijken and enter in anciënniteit ${value}
    Click    ${afwijken_button}
    ${seniority_field}=    Get element    data-testid=minimum-seniority-months-edit
    Scroll To Element  ${seniority_field}
    Wait For Elements State    ${seniority_field}    visible    timeout=10s
    Fill Text    ${seniority_field}    ${value}

I click Afwijken and enter a negative minimumanciënniteit
    Click    ${afwijken_button}
    ${seniority_field}=    Get element    data-testid=termination-reason-minimum-seniority-months-input-END_OF_EMPLOYMENT_DEFINED_PERIOD
    Wait For Elements State    ${seniority_field}    visible    timeout=10s
    Scroll To Element  ${seniority_field}
    Fill Text    ${seniority_field}    -1

I click Afwijken and enter a zero minimumanciënniteit
    Click    ${afwijken_button}
    ${seniority_field}=    Get element    data-testid=minimum-seniority-months-edit
    Scroll To Element  ${seniority_field}
    Fill Text    ${seniority_field}    0
    ${seniority_field}=    Get element    data-testid=termination-reason-minimum-seniority-months-input-END_OF_EMPLOYMENT_DEFINED_PERIOD
    Wait For Elements State    ${seniority_field}    visible    timeout=10s
    Scroll To Element  ${seniority_field}
    Fill Text  ${seniority_field}   0

I click Afwijken and enter in Basis bedrag ${amount}
    Click  ${afwijken_button}
    ${element}=  Get Element   id=baseAmount   #data-testid=sectoral-bonus-base-amount-input-edit
    Wait For Elements State    ${element}    visible    timeout=10s
    Scroll To Element  ${element}
    Fill Text  ${element}   ${amount}

I click Afwijken and enter in grenswaarden in dienst ${amount}
    Click  ${afwijken_button}
    ${element}=  Get Element  data-testid=bonus-day-limit-in-service-input-edit
    Wait For Elements State    ${element}    visible    timeout=10s
    Scroll To Element  ${element}
    Fill Text  ${element}   ${amount}

I click Afwijken and enter in grenswaarden uit dienst ${amount}
    Click  ${afwijken_button}
    ${element}=  Get Element  data-testid=bonus-day-limit-out-of-service-input-edit
    Wait For Elements State    ${element}    visible    timeout=10s
    Scroll To Element  ${element}
    Fill Text  ${element}   ${amount}

I cannot save the changes
    ${save_button}=    Get Element By Role    button    name=Opslaan
    ${visible}=    Run Keyword And Return Status
    ...    Wait For Elements State    ${save_button}    disabled    timeout=5s
    Should Be True    ${visible}    msg=save button should not be clickable when ancienniteit is negative

I can find performance element LEAVE_COMPELLING_REASONS in the list of performance elements for Sectorale premie under 'Ongelimiteerd gelijkgesteld'
    ${element}=  Get element  xpath=//*[@id="mat-expansion-panel-header-0"]//..//*[@data-testid="sectoral-bonus-unlimited-assimilated-work-time-elements"]//..//li[text()=" LEAVE_COMPELLING_REASONS "]
    ${visible}=    Run Keyword And Return Status
    ...    Wait For Elements State    ${element}    visible    timeout=10s
    Scroll To Element  ${element}
    Should Be True    ${visible}    msg=Element should be present in the list of performance elements for Sectorale premie under 'niet gelijkgesteld'

I click on first period available
    Click    css=[data-testid="wage-concept-search-results-accordion-header"] >> nth=0 

