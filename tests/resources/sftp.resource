*** Settings ***
Library    resources/test_helpers_sftp.py

*** Keywords ***
I check something has arrived in the FTP folder of ${application_part}
    Check Sftp Folder Contains Files    ${application_part}    ${ENV}
