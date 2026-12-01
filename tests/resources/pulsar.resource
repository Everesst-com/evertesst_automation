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
    IF  """${event}""" == "WageCalculationCalculatedPublicEvent"
        ${filtered_events}=  Filter Last Wage Calculation  events=${events}   wage_period_end_date=${wage_period_end_date}
        Log List  ${filtered_events}
        Capture Created Data    ${event}_${reference}   ${filtered_events}
        Set Suite Variable  ${events}  ${filtered_events}
    ELSE
        Capture Created Data    ${event}_${reference}   ${events}
        Set Suite Variable  ${events}  ${events}
    END

The ${event} payload should contain the field ${field}
    Should Not Be Empty  ${events}  msg=No events fetched yet, fetch the ${event} first
    Should Be Equal  ${events}[0][event]  ${event}  msg=Last fetched event is ${events}[0][event], not ${event}
    ${key_found}=  Is Key Found  ${events}[0][payload]  ${field}
    Should Be True  ${key_found}  msg='The field ${field} is not found in the ${event} payload: ${events}[0][payload]'
    #Dictionary Should Contain Key  ${events}[0][payload]  ${field}
    #...  msg=Field '${field}' not found in the ${event} payload
    
The ${event} payload should contain the fields ${fields}
    [Documentation]  The fields are a comma-separated list, e.g. "startDate, endDate, amount".
    @{field_list}=  Evaluate  [f.strip() for f in $fields.split(',')]
    FOR  ${field}  IN  @{field_list}
        The ${event} payload should contain the field ${field}
    END

The ${event} payload should not contain the field ${field}
    Should Not Be Empty  ${events}  msg=No events fetched yet, fetch the ${event} first
    Should Be Equal  ${events}[0][event]  ${event}  msg=Last fetched event is ${events}[0][event], not ${event}
    Dictionary Should Not Contain Key  ${events}[0][payload]  ${field}
    ...  msg=Field '${field}' should not be present in the ${event} payload

The ${event} payload should not contain the fields ${fields}
    [Documentation]  The fields are a comma-separated list, e.g. "startDate, endDate, amount".
    @{field_list}=  Evaluate  [f.strip() for f in $fields.split(',')]
    FOR  ${field}  IN  @{field_list}
        The ${event} payload should not contain the field ${field}
    END

The ${event} payload field ${field} should be in ISO-8601 notation
    The ${event} payload should contain the field ${field}
    ${value}=  Find Object By Key  ${events}[0][payload]  ${field}
    ${is_iso}=  Run Keyword And Return Status
    ...  Should Be True  'T' in $value and datetime.datetime.fromisoformat($value).tzinfo is not None
    Should Be True  ${is_iso}  msg=Field '${field}' value '${value}' is not an ISO-8601 datetime with timezone in the ${event} payload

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
