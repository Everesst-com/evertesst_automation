*** Settings ***
Library   Browser
Library    resources/robot_client.py
Suite Setup  Open Browser and logon

*** Variables ***
${client}
${BROWSER}  chromium
${page}
${env}  test
${correlation_id}
${report_created}   1
${ui_tests}  ${True}

*** Keywords ***
Open Browser and logon
    ${uuid}=    Evaluate    uuid.uuid4()    modules=uuid
    Set Global Variable  ${correlation_id}  ${uuid}
    ${client} =   Init Client    env=${ENV}    use_mock=False   ess_correlation_id=${correlation_id}
    Set Global Variable    ${client}  ${client}
    Set Global Variable    ${ENV}
    Set Global Variable    ${report_created}
    Set Global Variable    ${ui_tests}
    Set Suite Metadata   name=Environment   value=${ENV}  append=True  top=True  separator=${SPACE}
    Set Suite Metadata   name=Base URL   value=${client.get_base_url()}  append=True  top=True  separator=${SPACE}
    Log  message=The value of the variable: ${report_created}
    Log  message=The value of the variable: ${ui_tests}