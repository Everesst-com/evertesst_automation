"""
Invoke tasks for project automation.
"""
from pathlib import Path
from invoke import task


@task
def install(c):
    """Install project dependencies from requirements.txt"""
    c.run("poetry install")

@task(
    help={
        "tag_name": "optional tag name to filter tests by",
        "env_name": "optional environment to run tests against (default: test)"
    }
)
def api(c, tag_name=None, env_name="test"):
    """Run Robot Framework tests located in the tests/ directory."""
    project_root = Path.cwd()
    env = {"PYTHONPATH": str(project_root)}
    if tag_name:
        filtered=f' -i {tag_name}'
    else:
        filtered=''
    print(
        'robot -P ./libraries -P ./resources -P ./ -P ./tests '
        +f'{filtered} -d results -x junit-report.xml -T -v ENV:{env_name} '
        +'--listener EndpointCoverageListener ./tests'
    )
    #c.run(
    #    'robot -P ./libraries -P ./resources -P ./ -P ./tests '
    #    +f'{filtered} -d results -x junit-report.xml -T -v ENV:{env_name} '
    #    +'--listener EndpointCoverageListener ./tests',
    #    env=env
    #)

@task(
    help={
        "tag_name": "optional tag name to filter tests by",
        "env_name": "optional environment to run tests against (default: test)"
    }
)
def ui(c, tag_name=None, env_name="test"):
    """Run Robot Framework tests located in the business-configuration/ directory."""
    project_root = Path.cwd()
    env = {"PYTHONPATH": str(project_root)}
    if tag_name:
        filtered=f' -i {tag_name}'
    else:
        filtered=''

    c.run(
        'robot -P ./libraries -P ./resources -P ./ -P ./business-configuration '
        +f'{filtered} -d ui-results -x junit-report.xml -T -v ENV:{env_name} '
        +'--listener EndpointCoverageListener ./business-configuration',
        env=env
    )

@task
def collect(c):
    """Collect and display all tests without running them"""
    project_root = Path.cwd()
    env = {"PYTHONPATH": str(project_root)}
    c.run(
        'robot -P ./libraries -P ./resources -P ./ -P ./tests -d results --dryrun ./tests',
        env=env
    )

@task
def sync(c, env_name="test"):
    """Fetch and generate service specifications"""
    project_root = Path.cwd()
    spec_dir = project_root / "resources" / "services" / "specs"
    service_dir = project_root / "resources" / "services"

    env = {"PYTHONPATH": str(project_root)}
    c.run(
        f'python -m resources.sync.fetch_and_generate --env={env_name} --spec-dir="{spec_dir}" --service-dir="{service_dir}"',
        env=env
    )

@task
def ReportToTestRail(c):
    """Read Robot Framework output and report results to TestRail"""
    c.run('python ReportToTestRail.py')

@task
def terminal(c):
    """Open an interactive terminal session with the project environment"""
    c.run('python terminal')
