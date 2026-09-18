*** Settings ***
Library  Browser

*** Keywords ***
Verify Element
    [Arguments]  ${element}
    [Documentation]  Wait for element until it is stable
    Wait For Elements State  ${element}  stable

Verify Element with Timeout
    [Arguments]  ${element}  ${timeout}
    [Documentation]  Wait for element until it is stable
    Wait For Elements State  ${element}  stable  timeout=${timeout}

Verify Element not Available
    [Arguments]  ${element}
    [Documentation]  Wait for element is not available
    Wait For Elements State  ${element}  hidden

Verify Element disabled
    [Arguments]  ${element}
    [Documentation]  Wait for element is not available
    Wait For Elements State  ${element}  disabled

Verify Element disabled with Timeout
    [Arguments]  ${element}  ${timeout}
    [Documentation]  Wait for element is not available
    Wait For Elements State  ${element}  disabled  ${timeout}

Verify Element has text
    [Arguments]  ${element}  ${text}
    [Documentation]  Validate element have specific text
    Verify Element  ${element}\[.="${text}"]

Verify Elements has text
    [Arguments]  ${elements}  ${text}
    [Documentation]  Validate elements have specific text
    FOR  ${element}  IN  @{elements}
        Verify Element  ${element}\[.="${text}"]
    END

Verify Element has value
    [Arguments]  ${element}  ${value}
    [Documentation]  Validate element have specific value
    Verify Element  ${element}\[@value="${value}"]

Verify Elements has value
    [Arguments]  ${elements}  ${value}
    [Documentation]  Validate element have specific value
    FOR  ${element}  IN  @{elements}
        Verify Element  ${element}\[@value="${value}"]
    END

Search Wage Concept By Name Joint Committee And Company
    [Arguments]    ${name}    ${joint_committee}    ${company}=${None}
    Click    [data-testid="wage-concept-name-search-input"] svg
    Click    role=option[name="${name}"]
    Click    [data-testid="joint-committee-search-input"] svg
    Click    role=option[name="${joint_committee}"]
    IF   ${{$company is not None}}
        Log  message=Will use the company: ${company}
        Click    [data-testid="company-search-input"]
        Fill Text    [data-testid="company-search-input"]     ${company}
        Click    [data-testid="company-search-dropdown-option"] >> nth=0 
    END
    Click    [data-testid="search-submit-button"]

I click on first period available
    Click    css=[data-testid="wage-concept-search-results-accordion-header"] >> nth=0 

I press Afwijken
    ${afwijken_button}=    Get Element By Role    button    name=Afwijken
    Wait For Elements State    ${afwijken_button}    visible    timeout=10s
    Set Test Variable    ${afwijken_button}    ${afwijken_button}