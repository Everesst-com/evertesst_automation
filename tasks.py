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
        "tag_name": "optional tag name to filter tests by"
    }
)
def test(c, tag_name=None):
    """Run Robot Framework tests located in the tests/ directory."""
    project_root = Path.cwd()
    env = {"PYTHONPATH": str(project_root)}
    if tag_name:
        filtered=f' -i {tag_name}'
    else:
        filtered=''

    c.run(
        f'robot -P ./libraries -P ./resources -P ./ -P ./tests {filtered} -d results -x junit-report.xml -T  ./tests',
        env=env
    )

# @task
# def test(c, env_name="dev", test_file=None, test_name=None, exact=True):
#     """Run pytest with specified environment configuration (default: dev) and optional test file/name.
    
#     Args:
#         env_name: Environment configuration to use (default: dev) - short flag: -e
#         test_file: Optional test file name/path (e.g., 'test_example.py' or 'tests/test_example.py') - short flag: -t
#         test_name: Optional test name/pattern to run specific tests (e.g., 'test_function' or 'TestClass::test_method') - short flag: -s
#         exact: If True, match test name exactly; if False, use pattern matching (default: True) - short flag: -x
#     """
#     project_root = Path.cwd()    
#     env = {"PYTHONPATH": str(project_root)}
    
#     # Build test target (file path or default to all tests)
#     if test_file:
#         test_target = f" {test_file}"
#     else:
#         test_target = ""
    
#     # Build test name filter
#     if test_name:
#         if exact:
#             # Use direct test specification for exact matching (searches for exact node id)
#             test_filter = f" -k \"{test_name} and not ({test_name}_)\""
#         else:
#             # Use pattern matching
#             test_filter = f" -k \"{test_name}\""
#     else:
#         test_filter = ""
    
#     c.run(
#         f'pytest -rAs --env={env_name} --disable-warnings{test_target}{test_filter}',
#         env=env
#     )


@task
def collect(c):
    """Collect and display all tests without running them"""
    project_root = Path.cwd()
    env = {"PYTHONPATH": str(project_root)}
    c.run(
        f'pytest --collect-only',
        env=env
    )


@task
# def sync(c):
#     """Fetch and generate service specifications"""
#     project_root = Path.cwd()
#     spec_dir = project_root / "src" / "services" / "specs"
#     service_dir = project_root / "src" / "services"
    
#     env = {"PYTHONPATH": str(project_root)}
#     c.run(
#         f'python -m src.sync.fetch_and_generate --env=test --spec-dir="{spec_dir}" --service-dir="{service_dir}"',
#         env=env
#     )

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