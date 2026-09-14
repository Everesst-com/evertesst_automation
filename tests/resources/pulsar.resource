*** Settings ***
Library    resources/test_helper_pulsar.py
Library    resources/test_helpers_events.py
Library    resources/api/pulsar/pulsar_cleanup.py
Library    Collections

*** Variables ***
${client}
${pulsar_client}
${ENV}
${events}

*** Keywords ***
Pulsar cleanup
    ${pulsar_client}=  Open Pulsar Client  allow_log=True
    Clean up  env=${ENV}  pulsar_client=${pulsar_client}
    ${pulsar_client}=  Open Pulsar Client
    Set Suite Variable  ${pulsar_client}  ${pulsar_client}

The pulsar event ${event_type} is created for ${entity_id} checking on error ${key_to_check}
    ${events}=  Pulsar Event Reader For Ess Ref  pulsar_client=${pulsar_client}  env=${ENV}  event_name=${event_type}  ess_reference=${entity_id}
    ${length}=  Get Length  ${events}
    Should Be True   ${length} > 0  msg=f"No todo item found for ${event_type} and key: ${entity_id}"
    ${result}=  Find In Todo Event  todo_events=${events}  ess_ref=${entity_id}  validation_err=${key_to_check}
    Log Dictionary  ${result}
    ${length}=  Get Length  ${result}
    Should Be True   ${length} > 0  msg="No validation error found for: ${key_to_check}"

The pulsar event ${event_type} is created for ${entity_id} checking on error ${key_to_check} and ${other_key_to_check}
    ${events}=  Pulsar Event Reader For Ess Ref  pulsar_client=${pulsar_client}  env=${ENV}  event_name=${event_type}  ess_reference=${entity_id}
    Should Not Be Empty  ${events}  msg="No event ${event_type} found for ${entity_id}"
    ${length}=  Get Length  ${events}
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
    Log List  ${events}


The pulsar ${event} events should contain data for the company with reference ${company_ess_reference}
    [Arguments]  ${timeout_milliseconds}=700   ${timeout_seconds}=2  ${break_on_first_occurrence}=${False}
    ${events}=  Pulsar Event Reader For Ess Ref  pulsar_client=${pulsar_client}  env=${ENV}  event_name=${event}  
    ...    ess_reference=${company_ess_reference}  timeout_milliseconds=${timeout_milliseconds}  timeout_seconds=${timeout_seconds}  
    ...    break_on_first_occurrence=${break_on_first_occurrence}
    ${length}=  Get Length  ${events}
    Should Be True  ${length}>0  msg="No event ${event} found for company: ${company_ess_reference}"
    Log List  ${events}
    Set Suite Variable  ${events}  ${events}

The pulsar ${event} events should contain data for the person with reference ${person_ess_reference}
    [Arguments]  ${timeout_milliseconds}=700   ${timeout_seconds}=2  ${break_on_first_occurrence}=${False}
    ${events}=  Pulsar Event Reader For Ess Ref  pulsar_client=${pulsar_client}  env=${ENV}  event_name=${event}  
    ...    ess_reference=${person_ess_reference}  timeout_milliseconds=${timeout_milliseconds}  timeout_seconds=${timeout_seconds}  
    ...    break_on_first_occurrence=${break_on_first_occurrence}
    ${length}=  Get Length  ${events}
    Should Be True  ${length}>0  msg="No event ${event} found for company: ${person_ess_reference}"
    Log List  ${events}
    Set Suite Variable  ${events}  ${events}

The pulsar ${event} events should contain data for the reference ${ess_reference} with retry
    [Arguments]  ${timeout_milliseconds}=600   ${timeout_sec}=1
    ${events}=  Pulsar Event Reader For Ess Ref With Retry  
    ...    pulsar_client=${pulsar_client}  env=${ENV}  event_name=${event}  ess_reference=${ess_reference}
    ...    timeout_seconds=${timeout_sec}  timeout_milliseconds=${timeout_milliseconds}
    Log List  ${events}
    Set Suite Variable  ${events}  ${events}

The pulsar ${event} event should contain data with reference ${reference}
    [Arguments]  ${timeout_milliseconds}=700 
    ${events}=   Read Pulsar Message
    ...    pulsar_client=${pulsar_client}
    ...    env=${ENV}
    ...    event=${event}
    ...    ess_reference=${reference}
    ...    timeout_milliseconds=${timeout_milliseconds}
    Log List  ${events}
    Set Suite Variable  ${events}  ${events}