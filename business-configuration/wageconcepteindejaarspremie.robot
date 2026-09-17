*** Settings ***
Suite Setup      I create a company and an agreement
Resource         login.resource
Resource         company_and_agreement.resource
Resource         CommonAction.robot
Library          ExceptionTracebackListener.py   ${report_created}   ERROR  ${ui_tests}

Test Teardown    Test evidence  ${TEST_NAME}

*** Variables ***
${ENV}
${afwijken_button}
${seniority_field}

*** Test Cases ***
Verify Afwijken cannot save negative anciënniteit voorwaarde for Eindejaarspremie
    [Documentation]    Open Business Configuration UI on TST with credentials dev1 (user/password dev1),
    ...    search Eindejaarspremie with Paritair comité 200 and a werkgever, then verify Afwijken cannot save
    ...    when anciënniteit (Anciënniteitsvoorwaarde in dienst) is negative
    [Tags]    UI  C_6498
    Given Login as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Eindejaarspremie
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    Then I can press Afwijken
    When I click Afwijken and enter in anciënniteit -1
    Then I cannot save the changes

Verify Afwijken cannot save zero anciënniteit voorwaarde for Eindejaarspremie
    [Documentation]    Open Business Configuration UI on TST with credentials dev1 (user/password dev1),
    ...    search Eindejaarspremie with Paritair comité 200 and a werkgever, then verify Afwijken cannot save
    ...    when anciënniteit (Anciënniteitsvoorwaarde in dienst) is zero
    [Tags]    UI  C_6499
    Given Login as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Eindejaarspremie
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    Then I can press Afwijken
    When I click Afwijken and enter in anciënniteit 0
    Then I cannot save the changes

Verify that I cannot save when there is a zero value for the anciënniteit in a Terminarion reason
    [Tags]    UI  C_6488
    Given Login as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Eindejaarspremie
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    Then I can press Afwijken
    ANd I click Afwaijken and enter in a termination reason the anciënniteit to 0
    
Verify that I cannot save when there is a negative value for the anciënniteit in a Terminarion reason
    [Tags]    UI  C_6489
    Given Login as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Eindejaarspremie
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    Then I can press Afwijken
    ANd I click Afwaijken and enter in a termination reason the anciënniteit to -1
    
Verify Afwijken cannot save negative value of month of referentiedatum for Eindejaarspremie
    [Documentation]    Open Business Configuration UI on TST with credentials dev1 (user/password dev1),
    ...    search Eindejaarspremie with Paritair comité 200 and a werkgever, then verify Afwijken
    ...    cannot save when anciënniteit (minimumanciënniteit (in maanden)) is negative
    [Tags]    UI  PYP-6630  C_13123
    Given Login as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Eindejaarspremie
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    Then I can press Afwijken
    When I click Afwijken and I enter in month of referentiedatum -1
    Then I cannot save the changes

Verify Afwijken cannot save zero value of month of referentiedatum for Eindejaarspremie
    [Documentation]    Open Business Configuration UI on TST with credentials dev1 (user/password dev1),
    ...    search Eindejaarspremie with Paritair comité 200 and a werkgever, then verify Afwijken
    ...    cannot save when anciënniteit (Anciënniteitsvoorwaarde in dienst) is zero
    [Tags]    UI  PYP-6630  C_13124
    Given Login as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Eindejaarspremie
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    Then I can press Afwijken
    When I click Afwijken and I enter in month of referentiedatum 0
    Then I cannot save the changes   

Verify Afwijken cannot save zero in day of referentiedatum for Eindejaarspremie
    [Documentation]    Open Business Configuration UI on TST with credentials dev1 (user/password dev1),
    ...    search Eindejaarspremie with Paritair comité 200 and a werkgever, then verify Afwijken
    ...    cannot save when anciënniteit (minimumanciënniteit (in maanden)) is negative
    [Tags]    UI  PYP-6630  C_13125
    Given Login as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Eindejaarspremie
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    Then I can press Afwijken
    When I click Afwijken and I enter in day of referentiedatum 0
    Then I cannot save the changes

Verify Afwijken cannot save negative value of day of referentiedatum for Eindejaarspremie
    [Documentation]    Open Business Configuration UI on TST with credentials dev1 (user/password dev1),
    ...    search Eindejaarspremie with Paritair comité 200 and a werkgever, then verify Afwijken
    ...    cannot save when anciënniteit (minimumanciënniteit (in maanden)) is negative
    [Tags]    UI  PYP-6630  C_13129
    Given Login as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Eindejaarspremie
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    Then I can press Afwijken
    When I click Afwijken and I enter in day of referentiedatum -1
    Then I cannot save the changes

Verify Afwijken cannot save negative percentage basisbedrag for Eindejaarspremie for Eindejaarspremie
    [Documentation]    Open Business Configuration UI on TST with credentials dev1 (user/password dev1),
    ...    search Eindejaarspremie with Paritair comité 200 and a werkgever, then verify Afwijken
    ...    cannot save when percentage basis bedrag is negative
    [Tags]    UI  PYP-6630  C_13126
    Given Login as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Eindejaarspremie
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    When I can press Afwijken
    And I click Afwijken and enter a percentage of -1 bij basis bedrag
    Then I cannot save the changes

Verify Afwijken cannot save when percentage basisbedrag is more then 100 for Eindejaarspremie
    [Documentation]    Open Business Configuration UI on TST with credentials dev1 (user/password dev1),
    ...    search Eindejaarspremie with Paritair comité 200 and a werkgever, then verify Afwijken
    ...    cannot save when percentage basis bedrag is negative
    [Tags]    UI  PYP-6630  C_13127
    Given Login as dev
    And I open the Loonbegrip tab
    And Search Wage Concept By Name Joint Committee And Company
    ...    name=Eindejaarspremie
    ...    joint_committee=200
    ...    company=${result}[company][company_ess_reference]
    When I can press Afwijken
    And I click Afwijken and enter a percentage of 101 bij basis bedrag
    Then I cannot save the changes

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
    Wait For Elements State    ${seniority_field}    visible    timeout=10s
    Scroll To Element  ${seniority_field}
    Fill Text    ${seniority_field}    ${value}

I click Afwijken and I enter in day of referentiedatum ${amount}
    Click    ${afwijken_button}
    ${seniority_field}=    Get element    data-testid=bonus-day-limit-in-service-input-edit
    Wait For Elements State    ${seniority_field}    visible    timeout=10s
    Scroll To Element  ${seniority_field}
    Fill Text    ${seniority_field}    ${amount}

I click Afwijken and I enter in month of referentiedatum ${value}
    Click    ${afwijken_button}
    ${seniority_field}=    Get element    data-testid=bonus-day-limit-out-of-service-input-edit
    Wait For Elements State    ${seniority_field}    visible    timeout=10s
    Scroll To Element  ${seniority_field}
    Fill Text    ${seniority_field}    ${value}

I click Afwijken and enter a percentage of ${amount} bij basis bedrag
    Click    ${afwijken_button}
    ${seniority_field}=    Get element    data-testid=end-of-year-bonus-base-amount-percentage-input-edit
    Wait For Elements State    ${seniority_field}    visible    timeout=10s
    Scroll To Element  ${seniority_field}
    Fill Text    ${seniority_field}    ${amount}

I click Afwaijken and enter in a termination reason the anciënniteit to ${value}
    Click    ${afwijken_button}
    ${seniority_field}=    Get element    data-testid=termination-reason-minimum-seniority-months-input-END_OF_EMPLOYMENT_DEFINED_PERIOD
    Wait For Elements State    ${seniority_field}    visible    timeout=10s
    Scroll To Element  ${seniority_field}
    Fill Text    ${seniority_field}    ${value}

I cannot save the changes
    ${save_button}=    Get Element By Role    button    name=Opslaan
    ${visible}=    Run Keyword And Return Status
    ...    Wait For Elements State    ${save_button}    disabled    timeout=5s
    Should Be True    ${visible}    msg=save button should not be clickable when ancienniteit is negative