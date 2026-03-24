*** Settings ***
Documentation     Verify that base amount is included in the WageCalculationCalculatedPublicEvent.
Library    resources/test_helpers.py
Library    resources/test_helpers_events.py
Library    resources/utils/json_helpers.py
Library    Collections

*** Variables ***
${client}
${result}
${factory}
${start_date}
${end_date}
${event_result}
${wage_result_details}

*** Test Cases ***
Verify that base amount is included in the wageCalculationsCalculated event
    [Documentation]    Verify that base amount is included in the wageCalculationsCalculated event.
    [Tags]  C_6509  CalculationEvents  BaseAmount  ManagingDirector
    Given I have created a company, an employee and a managing director agreement with a base amount wage element
    When I perform and finalize a wage calculation
    And I can capture the wageCalculationsCalculated event
    And I retrieve the wage calculation details
    Then The calculated event should include baseAmount for wage elements with the correct value

*** Keywords ***
I have created a company, an employee and a managing director agreement with a base amount wage element
    ${wage_period_end_date}=    Get Date   month=1   day=31
    ${c}=    Create Base Setup
    ...    client=${client}
    ...    prefix=baevt
    ...    agreement_type=managing_director
    ...    wage_validation_end_date=${wage_period_end_date}
    Set Suite Variable    ${result}   ${c}[1]
    Set Suite Variable    ${factory}   ${c}[0]
    Set Suite Variable    ${start_date}   ${c}[2]
    Set Suite Variable    ${end_date}   ${wage_period_end_date}
    Should Not Be Empty   ${result}[wage_validation][results]  msg=The wage validation results should not be empty

I perform and finalize a wage calculation
    ${r}=  Complete Wage Calculation   factory=${factory}   end_date=${end_date}   start_date=${start_date}
    Should Not Be Empty   ${r}   msg=Wage calculation finalization failed
    Set Suite Variable   ${finalization_result}   ${r}

I can capture the wageCalculationsCalculated event
    ${calc_id}=    Set Variable    ${result}[wage_validation][results][0][wageCalculationId]
    ${r}=   Get Wage Calculation Event   client=${client}  wage_calculation_id=${calc_id}
    ...    event_type=WageCalculationCalculatedPublicEvent  event_name=wage-calculation-v3
    Should Not Be Empty   ${r}  msg=Expected WageCalculationCalculatedPublicEvent not found
    Set Suite Variable   ${event_result}   ${r}

I retrieve the wage calculation details
    ${calc_id}=    Set Variable    ${result}[wage_validation][results][0][wageCalculationId]
    ${details}=    Get Wage Calculation Details   factory=${factory}   wage_calculation_id=${calc_id}
    Should Not Be Empty    ${details}    msg=Wage calculation details should not be empty
    Set Suite Variable    ${wage_result_details}    ${details}

The calculated event should include baseAmount for wage elements with the correct value
    ${payload}=    Set Variable    ${event_result}[payload]

    # Expected source of truth: wage calculation details (wage-finalization-component /v1/wageresults/{wageCalculationId})
    # We search both structures for wage elements having baseAmount and compare per wage element code.
    ${expected_map}=    Build BaseAmount Map From Wage Details    ${wage_result_details}
    Should Not Be Empty    ${expected_map}    msg=No baseAmount entries found in wage calculation details to compare against

    ${event_map}=    Build BaseAmount Map From Calculated Event Payload    ${payload}
    Should Not Be Empty    ${event_map}    msg=No baseAmount entries found in calculated event payload

    Compare BaseAmount Maps    ${expected_map}    ${event_map}

Build BaseAmount Map From Wage Details
    [Arguments]    ${details}
    ${map}=    Create Dictionary

    ${containers}=    Find Objects By Key    obj=${details}    target_key=calculatedWageElements
    FOR    ${container}    IN    @{containers}
        ${is_list}=    Evaluate    isinstance($container, list)
        IF    not ${is_list}
            CONTINUE
        END
        FOR    ${el}    IN    @{container}
            ${has_code}=    Run Keyword And Return Status    Dictionary Should Contain Key    ${el}    code
            ${has_base}=    Run Keyword And Return Status    Dictionary Should Contain Key    ${el}    baseAmount
            IF    ${has_code} and ${has_base}
                Set To Dictionary    ${map}    ${el}[code]=${el}[baseAmount]
            END
        END
    END

    # Fallback for alternate naming used elsewhere in repo (wageCode)
    ${containers}=    Find Objects By Key    obj=${details}    target_key=wageElements
    FOR    ${container}    IN    @{containers}
        ${is_list}=    Evaluate    isinstance($container, list)
        IF    not ${is_list}
            CONTINUE
        END
        FOR    ${el}    IN    @{container}
            ${has_code}=    Run Keyword And Return Status    Dictionary Should Contain Key    ${el}    wageCode
            ${has_base}=    Run Keyword And Return Status    Dictionary Should Contain Key    ${el}    baseAmount
            IF    ${has_code} and ${has_base}
                Set To Dictionary    ${map}    ${el}[wageCode]=${el}[baseAmount]
            END
        END
    END

    RETURN    ${map}

Build BaseAmount Map From Calculated Event Payload
    [Arguments]    ${payload}
    ${map}=    Create Dictionary

    ${containers}=    Find Objects By Key    obj=${payload}    target_key=calculatedWageElements
    FOR    ${container}    IN    @{containers}
        ${is_list}=    Evaluate    isinstance($container, list)
        IF    not ${is_list}
            CONTINUE
        END
        FOR    ${el}    IN    @{container}
            ${has_code}=    Run Keyword And Return Status    Dictionary Should Contain Key    ${el}    code
            ${has_base}=    Run Keyword And Return Status    Dictionary Should Contain Key    ${el}    baseAmount
            IF    ${has_code} and ${has_base}
                Set To Dictionary    ${map}    ${el}[code]=${el}[baseAmount]
            END
        END
    END

    RETURN    ${map}

Compare BaseAmount Maps
    [Arguments]    ${expected_map}    ${event_map}

    ${expected_keys}=    Get Dictionary Keys    ${expected_map}
    FOR    ${code}    IN    @{expected_keys}
        ${has_in_event}=    Run Keyword And Return Status    Dictionary Should Contain Key    ${event_map}    ${code}
        Should Be True    ${has_in_event}    msg=Event payload missing baseAmount for wage element code ${code}

        ${expected}=    Get From Dictionary    ${expected_map}    ${code}
        ${actual}=      Get From Dictionary    ${event_map}      ${code}

        # Compare as numbers when possible, otherwise fall back to string equality.
        ${are_numbers}=    Evaluate    isinstance($expected, (int, float)) and isinstance($actual, (int, float))
        IF    ${are_numbers}
            Should Be Equal As Numbers    ${actual}    ${expected}    msg=baseAmount mismatch for code ${code}
        ELSE
            Should Be Equal    ${actual}    ${expected}    msg=baseAmount mismatch for code ${code}
        END
    END
