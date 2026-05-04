*** Settings ***
Suite Setup   Setup Client
Library    resources/robot_client.py
Library    DateTime

*** Variables ***
${ENV}    test
${client}

*** Keywords ***
Setup Client
    ${client} =   Init Client    env=${ENV}    use_mock=False 
    Set Global Variable    ${client}  ${client}
    Set Global Variable    ${ENV}
    Set Suite Metadata   name=Environment   value=${ENV}  append=True  top=True  separator=${SPACE}
    Set Suite Metadata   name=Base URL   value=${client.get_base_url()}  append=True  top=True  separator=${SPACE}