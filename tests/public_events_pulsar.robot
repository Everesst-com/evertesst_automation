*** Settings ***
Library    resources/api/pulsar/pulsar_collect.py
Library    resources/test_helpers.py
Library    utils/json_helpers.py
Library    Collections

*** Variables ***
${client}
${ENV}
${pulsar_client}
${result}

*** Variables ***
${factory}
*** test cases ***
I can get pulsar events
    [Documentation]
    [Tags]  WIP
    Given I get a list of all pulsar events for reference ${EMPTY}

*** Keywords ***
I get a list of all pulsar events for reference ${reference}
    ${events}=  Collect All Events  env=${ENV}  search_ref=${reference}
    Log List  ${events}