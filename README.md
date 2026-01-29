# evertesst_automation
The test automation framework for Everesst.

## Project Structure

```
.
├── config/
│   └── config.yaml          # Application configuration
├── logs/                    # Application logs
├── libraries                # The specif builder Class files
├── resources/               # The folder with all resources in it
│   └── actions/             # Workflow actions 
│   └── api/                 # The API specific files
│   └── config/              # To load the correct config
│   └── sync/                # The files needed to sync the API config
│   └── utils/               # Some useful utils
├── tests/                   # Test suite
│   └── __init__.robot       # The test setup file in here you can set the environment to test on
├── .env                     # Environment variables (gitignored)
├── .python-version          # Python version specification
├── tasks.py                 # Task automation (PyInvoke)
└── Readme.md                # This file
```

## Prerequisites

- Python (version specified in `.python-version`)
- Poetry

Can be installed by using: ```pip install poetry```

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

### Install dependencies

```sh
poetry install
```

## Task Commands

The project uses [PyInvoke](https://www.pyinvoke.org/) for task automation, ensuring cross-platform compatibility on Windows and Linux. Available commands are defined in `tasks.py`.

### `invoke install`
Installs project dependencies from `requirements.txt`.

```sh
invoke install
```

### `invoke test`
Runs the full test suite with the following configuration:
- **Environment**: `test`
- **Warnings**: Disabled
- **Exclusions**: Ignores tests in `tests/work_in_progress/`
- **Path**: Automatically sets `PYTHONPATH` to project root

```sh
invoke test
```

### `invoke collect`
Collects and lists all available tests without running them. Useful for:
- Viewing test inventory
- Debugging test discovery issues
- Understanding test organization

### `invoke sync`
Synchronizes OpenAPI specifications and generates service clients:
- **Environment**: `test`
- **Spec Directory**: `resources/services/specs`
- **Service Directory**: `resources/services`

```sh
invoke sync
```

This command fetches the latest API specifications and regenerates service client code.

### List All Available Tasks

```sh
invoke --list
```

## Testing

The project uses `Robot` for testing. Tests are organized by functionality:

- **`tests/basic.robot`**: Basic functionality tests
- **`tests/calculation_events.robot`**: Calculation event tests
- **`tests/career_break.robot`**: Multiple Career break scenario tests
- **`tests/wage_workflow.robot`**: Wage calculation workflow tests
- **`tests/company_car_todos.robot`**: The test around TODO's for company car
- **`tests/company_todos.robot`**: The test around TODO's for company car


### Test Configuration

Test configuration is managed through:
- **`pytest.ini`**: Pytest settings
- **`tests/conftest.py`**: Shared fixtures and configuration
- **`config/config.yaml`**: Application configuration

### Running Specific Tests
You can use the --tag-name option in the invoke test command to include all test that matches a tag name.
Example:
```bash
invoke test --tag-name=Regression
```

## Key Components

### Actions
- **`src/actions/events.py`**: `EventsWorkflow` for handling integration and public events
- **`src/actions/wages.py`**: Wage processing workflows

### Services
Located in `src/services/`, these provide integrations with external APIs:
- Service clients are auto-generated from OpenAPI specifications
- Specifications are stored in `src/services/specs/`

### Data Builders
The `BuilderFactory` pattern (in `src/data/builders/factory.py`) is used throughout tests to create complex test scenarios with:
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
```

## Development Workflow

1. **Install dependencies**: [Install instructions](#setup)
2. **Sync API specifications**: `invoke sync`
3. **Check test collection**: `invoke collect`
4. **Run tests**: `invoke test`

 ## Notes

- Tests in `tests/work_in_progress/` are automatically excluded from the main test suite
- The project uses async/await patterns extensively with `pytest-asyncio`
- All tests require a `client` fixture provided by `tests/conftest.py`
- Cross-platform compatibility is ensured through PyInvoke task definitions
- Service clients are automatically generated - do not manually edit generated service files

## Contributing

When adding new tests:
1. Start development in `tests/work_in_progress/`
2. Use the `BuilderFactory` for creating test data
3. Follow async/await patterns consistently
4. Add appropriate test documentation
5. Move to main test suite when complete and stable