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

*** Keywords ***
Open Browser and logon
    ${uuid}=    Evaluate    uuid.uuid4()    modules=uuid
    Set Global Variable  ${correlation_id}  ${uuid}
    ${client} =   Init Client    env=${ENV}    use_mock=False   ess_correlation_id=${correlation_id}
    Set Global Variable    ${client}  ${client}
    Set Global Variable    ${ENV}
    Set Suite Metadata   name=Environment   value=${ENV}  append=True  top=True  separator=${SPACE}
    Set Suite Metadata   name=Base URL   value=${client.get_base_url()}  append=True  top=True  separator=${SPACE}