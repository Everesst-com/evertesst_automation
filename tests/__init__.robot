*** Settings ***
Suite Setup   Setup Client
Suite Teardown  Report To TestRail
Library    resources/robot_client.py
Library    utils/TestRailReporter.py
Library    DateTime


*** Variables ***
${ENV}    test
${send_results}   ${False}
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

Report To TestRail
    IF    ${send_results}
        ${report_date}=  DateTime.Get Current Date  result_format=%Y%m%d
        Log To Console    Reporting results to TestRail...
        Report Results To Testrail  env=${ENV}  project_id=1  report_date=${report_date}
    END
    