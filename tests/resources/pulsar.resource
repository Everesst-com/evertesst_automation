*** Settings ***
Library    resources/test_helper_pulsar.py
Library    resources/test_helpers_events.py
Library    resources/api/pulsar/pulsar_cleanup.py
Library    Collections
Library    String
Library    utils/json_helpers.py

Library        ExceptionTracebackListener.py   ${report_created}   ERROR

*** Variables ***
${client}
${report_created}
${pulsar_client}
${ENV}
${events}
${wage_period_end_date}

*** Keywords ***
Pulsar cleanup
    [Documentation]  Opens the Pulsar client. Readers start at this moment (minus a clock-skew margin),
    ...  so no topic draining is needed.
    ${pulsar_client}=  Open Pulsar Client  allow_log=${True}
    Set Suite Variable  ${pulsar_client}  ${pulsar_client}

The pulsar event ${event_type} is created for ${entity_id} checking on error ${key_to_check}
    ${events}=  Read Pulsar Message
    ...    pulsar_client=${pulsar_client}
    ...    env=${ENV}
    ...    event=${event_type}
    ...    ess_reference=${entity_id}
    Log List  ${events}
    Capture Created Data    error_Event   ${events}
    ${length}=  Get Length  ${events}
    Should Be True   ${length} > 0  msg=f"No todo item found for ${event_type} and key: ${entity_id}"
    ${result}=  Find In Todo Event  todo_events=${events}  ess_ref=${entity_id}  validation_err=${key_to_check}
    Log Dictionary  ${result}
    ${length}=  Get Length  ${result}
    Should Be True   ${length} > 0  msg="No validation error found for: ${key_to_check}"

The pulsar event ${event_type} is created for ${entity_id} checking on error ${key_to_check} and ${other_key_to_check}
    ${events}=  Read Pulsar Message
    ...    pulsar_client=${pulsar_client}
    ...    env=${ENV}
    ...    event=${event_type}
    ...    ess_reference=${entity_id}
    Should Not Be Empty  ${events}  msg="No event ${event_type} found for ${entity_id}"
    ${length}=  Get Length  ${events}
    Capture Created Data    error_Event   ${events}
    Should Be True   ${length} > 0  msg=f"No todo item found for ${event_type} and key: ${entity_id}"
    ${result}=  Find In Todo Event  todo_events=${events}  ess_ref=${entity_id}  validation_err=${key_to_check}
    Log Dictionary  ${result}
    ${length}=  Get Length  ${result}
    Should Be True   ${length} > 0  msg="No validation error found for: ${key_to_check}"
    ${result}=  Find In Todo Event  todo_events=${events}  ess_ref=${entity_id}  validation_err=${other_key_to_check}
    Log Dictionary  ${result}
    ${length}=  Get Length  ${result}
    Should Be True   ${length} > 0  msg="No validation error found for: ${other_key_to_check}"

The pulsar event ${event} is created for ${entity_id} checking on all errors
    [Arguments]  ${timeout_milliseconds}=700 
    ${events}=   Read Pulsar Message
    ...    pulsar_client=${pulsar_client}
    ...    env=${ENV}
    ...    event=${event}
    ...    ess_reference=${entity_id}
    ...    timeout_milliseconds=${timeout_milliseconds}
    Should Not Be Empty  ${events}  msg="No event ${event} found for ${entity_id}"
    Capture Created Data    error_Event   ${events}
    ${length}=  Get Length  ${events}
    Should Be True  ${length}>0  msg="No event ${event} found for reference: ${entity_id}"
    Log List  ${events}


The pulsar ${event} events should contain data for the company with reference ${company_ess_reference}
    [Arguments]  ${timeout_milliseconds}=700
    ${events}=   Read Pulsar Message
    ...    pulsar_client=${pulsar_client}
    ...    env=${ENV}
    ...    event=${event}
    ...    ess_reference=${company_ess_reference}
    ...    timeout_milliseconds=${timeout_milliseconds}
    ${length}=  Get Length  ${events}
    Should Be True  ${length}>0  msg="No event ${event} found for company: ${company_ess_reference}"
    Log List  ${events}
    Set Suite Variable  ${events}  ${events}
    IF  """${event}""" == "WageCalculationCalculatedPublicEvent"
        ${filtered_events}=  Filter Last Wage Calculation  events=${events}   wage_period_end_date=${wage_period_end_date}
        Log List  ${filtered_events}
        Capture Created Data    ${event}_${company_ess_reference}   ${filtered_events}
    ELSE
        Capture Created Data    ${event}_${company_ess_reference}   ${events}
    END

The pulsar ${event} events should contain data for the person with reference ${person_ess_reference}
    [Arguments]  ${timeout_milliseconds}=700 
    ${events}=   Read Pulsar Message
    ...    pulsar_client=${pulsar_client}
    ...    env=${ENV}
    ...    event=${event}
    ...    ess_reference=${person_ess_reference}
    ...    timeout_milliseconds=${timeout_milliseconds}
    ${length}=  Get Length  ${events}
    Capture Created Data    ${event}_${person_ess_reference}   ${events}
    Should Be True  ${length}>0  msg="No event ${event} found for company: ${person_ess_reference}"
    Set Suite Variable  ${events}  ${events}
    IF  """${event}""" == "WageCalculationCalculatedPublicEvent"
        ${filtered_events}=  Filter Last Wage Calculation  events=${events}   wage_period_end_date=${wage_period_end_date}
        Log List  ${filtered_events}
        Capture Created Data    ${event}_${person_ess_reference}   ${filtered_events}
    ELSE
        Capture Created Data    ${event}_${person_ess_reference}   ${events}
    END

The pulsar ${event} event should contain data with reference ${reference}
    [Arguments]  ${timeout_milliseconds}=700 
    ${events}=   Read Pulsar Message
    ...    pulsar_client=${pulsar_client}
    ...    env=${ENV}
    ...    event=${event}
    ...    ess_reference=${reference}
    ...    timeout_milliseconds=${timeout_milliseconds}
    ${length}=  Get Length  ${events}
    Should Be True  ${length}>0  msg="No event ${event} found for reference: ${reference}"
    Log List  ${events}
    Set Suite Variable  ${events}  ${events}
    IF  """${event}""" == "WageCalculationCalculatedPublicEvent"
        ${filtered_events}=  Filter Last Wage Calculation  events=${events}   wage_period_end_date=${wage_period_end_date}
        Log List  ${filtered_events}
        Capture Created Data    ${event}_${reference}   ${filtered_events}
    ELSE
        Capture Created Data    ${event}_${reference}   ${events}
    END

The pulsar ${event} event should not contain data with reference ${reference}
    [Arguments]  ${timeout_milliseconds}=700 
    ${events}=   Read Pulsar Message
    ...    pulsar_client=${pulsar_client}
    ...    env=${ENV}
    ...    event=${event}
    ...    ess_reference=${reference}
    ...    timeout_milliseconds=${timeout_milliseconds}
    ${length}=  Get Length  ${events}
    Should Be True  ${length}==0  msg="There is an event ${event} found for ${reference}"
    Set Suite Variable  ${events}  ${events}
    IF  """${event}""" == "WageCalculationCalculatedPublicEvent"
        ${filtered_events}=  Filter Last Wage Calculation  events=${events}   wage_period_end_date=${wage_period_end_date}
        Log List  ${filtered_events}
        Capture Created Data    ${event}_${reference}   ${filtered_events}
    ELSE
        Capture Created Data    ${event}_${reference}   ${events}
    END