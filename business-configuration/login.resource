*** Settings ***
Library     Browser
Library     Collections
Variables   credentials.yaml

*** Variables ***
${env}
${BROWSER}  chromium
${page}

*** Keywords ***
Login as Role
    [Documentation]    Logs in using the credentials mapped to the given role.
    ...                Supported roles: PAYROLL_OFFICER, OPERATOR, BUSINESS_ANALYST, CONFIGURATOR
    [Arguments]        ${env}   ${role}
    New Browser  ${BROWSER}  headless=false  args=["--start-maximized"]
    New Context  acceptDownloads=true  viewport=None
    Set Browser Timeout  20s
    New Page  url=https://${env}.svevrsclsd001.everesst.kubeport.cegeka.com/business-configuration-ui
    # username
    ${username_field}=    Get Element By Role    textbox    name=username
    Wait For Elements State    ${username_field}    state=visible    timeout=1s  message="Username field not visible"
    ...    message=Username field not visible
    Fill Text    ${username_field}    ${${role}}[username]
    # password
    ${password_field}=    Get Element By Role    textbox    name=password
    Fill Text    ${password_field}    ${${role}}[password]
    # submit
    ${submit}=    Get Element    id=kc-login
    Click    ${submit}

Login as dev
    New Browser  ${BROWSER}  headless=false  args=["--start-maximized"]
    New Context  acceptDownloads=true  viewport=None
    Set Browser Timeout  20s
    New Page  url=https://${env}.svevrsclsd001.everesst.kubeport.cegeka.com/business-configuration-ui
    ${element}=  Get Element By Role  textbox  name=username
    Wait For Elements State  ${element}  state=visible  timeout=1s  message="Username field not visible"
    Fill Text  ${element}  dev1
    ${element}=  Get Element By Role  textbox  name=password
    Fill Text  ${element}  dev1
    ${element}=  Get Element  id=kc-login
    Click  ${element}

Test evidence
    [Arguments]  ${test}
    Take Screenshot  ${OUTPUTDIR}${/}${test}