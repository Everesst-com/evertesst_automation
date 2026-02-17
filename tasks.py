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
        "env_name": "optional environment to run tests against (default: test)",
        "publish_report": "whether to publish the report to TestRail (default: False)"
    }
)
def test(c, tag_name=None, env_name="test", publish_report=False):
    """Run Robot Framework tests located in the tests/ directory."""
    project_root = Path.cwd()
    env = {"PYTHONPATH": str(project_root)}
    if tag_name:
        filtered=f' -i {tag_name}'
    else:
        filtered=''

    c.run(
        f'robot -P ./libraries -P ./resources -P ./ -P ./tests {filtered} -d results -x junit-report.xml -T -v ENV:{env_name} -v send_results:{publish_report} ./tests',
        env=env
    )

@task
def collect(c):
    """Collect and display all tests without running them"""
    project_root = Path.cwd()
    env = {"PYTHONPATH": str(project_root)}
    c.run(
        f'robot -P ./libraries -P ./resources -P ./ -P ./tests -d results --dryrun ./tests',
        env=env
    )
    
@task
def sync(c):
    """Fetch and generate service specifications"""
    project_root = Path.cwd()
    spec_dir = project_root / "resources" / "services" / "specs"
    service_dir = project_root / "resources" / "services"
    
    env = {"PYTHONPATH": str(project_root)}
    c.run(
        f'python -m resources.sync.fetch_and_generate --env=test --spec-dir="{spec_dir}" --service-dir="{service_dir}"',
        env=env
    )