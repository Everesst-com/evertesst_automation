*** Settings ***
Library   Browser
Library    resources/robot_client.py
Suite Setup  Open Browser and logon

*** Variables ***
${client}
${BROWSER}  chromium
${page}
${env}  test

*** Keywords ***
Open Browser and logon
    ${client} =   Init Client    env=${ENV}    use_mock=False 
    Set Global Variable    ${client}  ${client}
    Set Global Variable    ${ENV}
    Set Suite Metadata   name=Environment   value=${ENV}  append=True  top=True  separator=${SPACE}
    Set Suite Metadata   name=Base URL   value=${client.get_base_url()}  append=True  top=True  separator=${SPACE}
    #New Browser  ${BROWSER}  headless=false
    #Set Browser Timeout  10s
    #New Page  url=https://${env}.svevrsclsd001.everesst.kubeport.cegeka.com/business-configuration-ui
    #${element}=  Get Element By Role  textbox  name=username
    #Wait For Elements State  ${element}  state=visible  timeout=1s  message="Username field not visible"
    #Fill Text  ${element}  dev1
    #${element}=  Get Element By Role  textbox  name=password
    #Fill Text  ${element}  dev1
    #${element}=  Get Element  id=kc-login
    #Click  ${element}