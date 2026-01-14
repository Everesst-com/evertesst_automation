*** Settings ***
Suite Setup   Setup Client
Library    resources/robot_client.py

*** Variables ***
${base_url}
${token_url}
${client_id}
${client_secret}
${username}
${password}
${client}

*** Keywords ***
Setup Client
    ${client} =   Init Client    env=test    use_mock=False 
    Set Global Variable    ${client}  ${client}