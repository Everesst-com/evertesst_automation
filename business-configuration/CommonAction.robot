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