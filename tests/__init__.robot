*** Settings ***
Suite Setup   Setup Client
Library    resources/robot_client.py

*** Variables ***
${ENV}    test3
${report_created}   0
${paralell}  ${False}
${client}
${correlation_id}

*** Keywords ***
Setup Client
    ${uuid}=    Evaluate    uuid.uuid4()    modules=uuid
    Set Global Variable  ${correlation_id}  ${uuid}
    ${client} =   Init Client    env=${ENV}    use_mock=False   ess_correlation_id=${correlation_id}
    Set Global Variable    ${client}  ${client}
    Set Global Variable    ${ENV}
    Set Global Variable    ${report_created}
    Set Global Variable    ${paralell}
    Set Suite Metadata   name=Environment   value=${ENV}  append=True  top=True  separator=${SPACE}
    Set Suite Metadata   name=Base URL   value=${client.get_base_url()}  append=True  top=True  separator=${SPACE}
    Log  message=The value of the variable: ${report_created}
    