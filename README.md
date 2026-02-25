# Everesst Test Automation
The test automation framework for Everesst.
This is build using the [Robot framework](https://robotframework.org/)
## Prerequisites
- Python (version specified in `.python-version`)
- Poetry
Poetry Can be installed by using: ```pip install poetry```
## Setup
### Configure Virtual env
For windows users:
Go to the folder: ```%APPDATA%\pypoetry```
create a new file called: config.toml
And add these following lines (and save the file):
```
[virtualenvs]
in-project = true
```
or you can use this command:
```poetry config virtualenvs.create true --local```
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

## Project Structure
```
├── config/
│   └── config.yaml          # Application configuration
├── logs/                    # Application logs
├── results/                 # The location of the report
├── libraries/               # The specific builder Class files
├── resources/               # The folder with all resources in it
│   └── actions/             # Workflow actions 
│   └── api/                 # The API specific files
│   └── config/              # To load the correct config
│   └── sync/                # The files needed to sync the API config
│   └── utils/               # Some useful utils
├── tests/                   # Test suite
│   └── __init__.robot       # Test setup file, you can set the environment to test on
├── .env                     # Environment variables (gitignored)
├── tasks.py                 # Task automation (PyInvoke)
└── Readme.md                # This file
```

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

## Testing
The project uses `Robot` for testing. 
Each file is a 'Test Suite'

### Running Specific Tests
You can use the --tag-name or -t option in the invoke test command to include all test that matches a tag name.
Example:
```sh
invoke test --tag-name=Regression
inv test -t WhiteCollar
```
#### Addressing other environment
You can use the --env-name or -e option in the invoke test command to specify against what environment the test will run.
```sh
invoke test --env-name=test2
inv test -e test2
```
## Key Components
### Actions
- **`resources/actions/events.py`**: `EventsWorkflow` for handling integration and public events
- **`resources/actions/wages.py`**: Wage processing workflows

### Services
Located in `resources/services/`, these provide integrations with external APIs:
- Service clients are auto-generated from OpenAPI specifications
- Specifications are stored in `resources/services/specs/`

### Data Builders
The `BuilderFactory` pattern (in `libraries/factory.py`) is used throughout tests to create complex test scenarios with:
- Company setup
- Employee agreements
- Working time schedules
- Wage calculations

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

# URLs
DEV_URL=https://dev.example.com
TEST_URL=https://test.example.com
TEST2_URL=https://test2.example.com
TOKEN_URL=https://auth.example.com/openid-connect/token

# TestRail user
TestRail_USER=
TestRail_API_TOKEN=
```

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
6. Make a merge request when test are stable