*** Settings ***
Library    resources/test_helpers_sftp.py
Library    Collections
Library    ExceptionTracebackListener.py   ${report_created}   ERROR

*** Variables ***
${ENV}
${report_created}
${lenght}
${amount_of_files}

*** Keywords ***
I check something has arrived in the FTP folder of ${application_part}
    [Arguments]  ${filter_current_date}=${False}
    ${files}=  Check Sftp Folder Contains Files    ${application_part}    ${ENV}    filter_current_date=${filter_current_date}
    Should Not Be Empty  ${files}
    Log List  ${files}
    ${lenght}=  Get Length  ${files}
    Set Test Variable  ${amount_of_files}  ${lenght}
