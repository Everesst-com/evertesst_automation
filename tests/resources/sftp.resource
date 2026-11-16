*** Settings ***
Library    resources/test_helpers_sftp.py
Library    Collections
Library    ExceptionTracebackListener.py   ${report_created}   ERROR

*** Variables ***
${ENV}
${report_created}

*** Keywords ***
I check something has arrived in the FTP folder of ${application_part}
    ${files}=  Check Sftp Folder Contains Files    ${application_part}    ${ENV}
    Should Not Be Empty  ${files}
    Log List  ${files}
