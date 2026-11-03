# Everesst Test Automation
The test automation framework for Everesst (API and UI).
This is build using the [Robot framework](https://robotframework.org/)
## Prerequisites
- Python (version specified in `.python-version`)
- Poetry
Poetry Can be installed by using: ```pip install poetry```
## Setup
### Install dependencies
```sh
poetry install --no-root
```
### Activating the Virtual env
In a powershell terminal execute: ``` poetry env activate```
It could be that Windows is not allowing you to 
Allow Scripts to be executed on your PC:
```ps
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy Unrestricted
```

Or start a python Terminal
### First time use for Web
```rfbrowser init```

## Task Commands
The project uses [PyInvoke](https://www.pyinvoke.org/) for task automation, ensuring cross-platform compatibility on Windows and Linux. Available commands are defined in `tasks.py`.

### `invoke install`
Installs project dependencies.
```sh
invoke install
```
### `invoke test`
Runs the full test suite with the following configuration:
- **Environment**: `test`
- **Warnings**: Disabled
```sh
invoke test
```
See also [running specific tests](#running-specific-tests)
### `invoke collect`
Collects and lists all available tests without running them. Useful for:
- Viewing test inventory
- Debugging test discovery issues
- Understanding test organization
```sh
invoke collect
```
### `invoke sync`
Synchronizes OpenAPI specifications and generates service clients:
- **Environment**: `test`
- **Spec Directory**: `resources/services/specs`
- **Service Directory**: `resources/services`
```sh
invoke sync
```

This command fetches the latest API specifications and regenerates service client code.

### `invoke ReportToTestRail`
This will report the Test results to TestRail.
Please use this only when you have executed: ```invoke test```
```sh
invoke ReportToTestRail
```

### List All Available Tasks
```sh
invoke --list
```

## Running tests
The project uses `Robot` for testing. 
Each file is a 'Test Suite'

### Checking files on SFTP
Add the `tests/resources/sftp.resource` resource to a suite to use the keyword:

```robot
*** Settings ***
Resource    tests/resources/sftp.resource

*** Test Cases ***
An application file arrives
    I check something has arrived in the FTP folder of payment-file
```

The keyword polls until the mapped SFTP directory contains a file (60 seconds by default). Configure the shared server credentials and application-part-to-directory mapping under `common.sftp` in `config/config.yaml`. SSH host keys must be trusted through the runner's system `known_hosts` file.

### Running Specific Tests
Currently we have 2 test suites:
- API
- UI
#### Running API Tests using a tag
You can use the --tag-name or -t option in the invoke test command to include all test that matches a tag name.
Example:
```sh
invoke api --tag-name=Regression
inv api -t WhiteCollar
```
#### Addressing other environment
You can use the --env-name or -e option in the invoke test command to specify against what environment the test will run.
```sh
invoke api --env-name=test2
inv api -e test2
```
#### Running UI Tests using a tag
You can use the --tag-name or -t option in the invoke test command to include all test that matches a tag name.
Example:
```sh
invoke ui --tag-name=Regression
inv ui -t WhiteCollar
```
#### Addressing other environment
You can use the --env-name or -e option in the invoke test command to specify against what environment the test will run.
```sh
invoke ui --env-name=test2
inv ui -e test2
```


## Environment Variables

Create a `.env` file in the project root for environment-specific configuration. This file is gitignored for security.

```env
# OAuth2 Client Credentials (default)
OAUTH_CLIENT_ID=your_client_id
OAUTH_CLIENT_SECRET=your_client_secret
OAUTH_SCOPE=openid profile email

# Optional: OAuth2 Password Credentials
OAUTH_USERNAME=your_username
OAUTH_PASSWORD=your_password

# Shared authentication endpoint
TOKEN_URL=https://auth.example.com/openid-connect/token

# TestRail
TESTRAIL_URL=https://everesst.testrail.io
TESTRAIL_USER=your.email@example.com
TESTRAIL_API_TOKEN=your_testrail_api_token
```

The API base URL defaults to `https://<environment>.svevrsclsd001.everesst.kubeport.cegeka.com`.
Shared settings are defined once in `config/config.yaml`; add an environment-specific
`base_url` under `environments` only when an environment uses a different host. The
SFTP authentication is also configured there as username `everesst-<environment>`
and password `everesst`.

## Development Workflow

1. **Install dependencies**: [Install instructions](#setup)
2. **Sync API specifications**: `invoke sync`
3. **Check test collection**: `invoke collect`
4. **Run tests**: `invoke test` [Running Test](#invoke-test)

## Notes
- Service clients are automatically generated - do not manually edit generated service files

## Contributing

When adding new tests:
1. Use the `BuilderFactory` for creating test data
2. Create a file with the extension `.robot`
3. Follow async/await patterns consistently
4. Add appropriate test documentation
5. Create a test in TestRail in the suite 'Automation' and in your test add a Tag with the test Case Id like C_*TestCaseId*
6. Make a merge request addressing the develop branch when test are stable