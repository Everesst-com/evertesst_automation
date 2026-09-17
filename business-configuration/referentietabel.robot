*** Settings ***
Documentation    This suite tests the edit capability of the "Looncodekaart" for different roles.
Library          Browser
Resource         login.resource

Test Teardown    Test evidence  ${TEST_NAME}

*** Variables ***
${ENV}

*** Test Cases ***
Verify that OPERATOR can view referentietabel BENEFIT_IN_KIND
    [Tags]  UI  C_7797
    Given Login as Role    ${ENV}    OPERATOR
    When I navigate to the referentietabel
    And I open a referentietabel
    Then I can see the referentietabel

Verify that CONFIGURATOR can view referentietabel BENEFIT_IN_KIND
    [Tags]  UI  C_7796
    Given Login as Role    ${ENV}    CONFIGURATOR
    When I navigate to the referentietabel
    And I open a referentietabel
    Then I can see the referentietabel

Verify that PAYROLL_OFFICER can view referentietabel BENEFIT_IN_KIND
    [Tags]  UI  C_7795
    Given Login as Role    ${ENV}    PAYROLL_OFFICER
    When I navigate to the referentietabel
    And I open a referentietabel
    Then I can see the referentietabel

*** Keywords ***
I navigate to the referentietabel
    Click    role=link[name="Referentietabellen"]  

I open a referentietabel
    Click    css=[data-testid="reference-tables-datatype-dropdown"] svg
    Click    role=option[name="BENEFIT_IN_KIND"]
    Wait For Elements State    role=cell[name="PC"] >> nth=0    visible    timeout=5s

I can see the referentietabel
    Wait For Elements State    role=columnheader[name="Startdatum"]    visible    timeout=5s
    Wait For Elements State    role=columnheader[name="Maandelijks bedrag"]    visible    timeout=5s
    Wait For Elements State    role=columnheader[name="Eenheidsbedrag"]    visible    timeout=5s
    Scroll To Element  role=columnheader[name="Eenheidsbedrag"]