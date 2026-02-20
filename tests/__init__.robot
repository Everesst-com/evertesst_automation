*** Settings ***
Suite Setup   Setup Client
Library    resources/robot_client.py
Library    utils/TestRailReporter.py
Library    DateTime


*** Variables ***
${ENV}    test
${base_url}
${token_url}
${client_id}
${client_secret}
${username}
${password}
${client}
${report_date}

*** Keywords ***
Setup Client
    ${client} =   Init Client    env=${ENV}    use_mock=False 
    Set Global Variable    ${client}  ${client}
    Set Suite Metadata   name=Environment   value=${ENV}  append=True  top=True  separator=${SPACE}
    Set Suite Metadata   name=Base URL   value=${client.get_base_url()}  append=True  top=True  separator=${SPACE}