*** Settings ***
Library          Browser
Resource         login.resource

Test Teardown    Test evidence  ${TEST_NAME}

*** Variables ***
${ENV}

*** Test Cases ***
Verify that BUSINESS_ANALYST cannot view wage concepts
    [Tags]  UI  C_7801
    Given Login as Role    ${ENV}    BUSINESS_ANALYST
    Then Acces to wage concepts should be denied

*** Keywords ***
I navigate to the wage code card
    Click    role=link[name="Looncodekaart"]
    Wait For Elements State    [data-testid="company-search-input"]    visible    timeout=10s

Acces to wage concepts should be denied
    Wait For Elements State    [data-testid="not-authorized-title"]    visible

