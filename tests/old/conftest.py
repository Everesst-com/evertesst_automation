from email.parser import Parser
import logging
import shutil
import pytest
import pytest_asyncio
import pytest_html
from datetime import datetime
from pathlib import Path
from resources.api.client import AsyncClient
from resources.api.mock_client import MockAsyncClient
from resources.config.loader import config_loader

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    extras = getattr(report, "extras", [])
    if report.when == "call":
        # always add url to report
        extras.append(pytest_html.extras.url("http://www.example.com/"))
        xfail = hasattr(report, "wasxfail")
        if (report.skipped and xfail) or (report.failed and not xfail):
            # only add additional html on failure
            extras.append(pytest_html.extras.html("<div>Additional HTML</div>"))
        report.extras = extras

@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    """Set a fresh log file with timestamp for each test run."""
    logs_dir = Path(config.rootdir) / "logs"
    logs_dir.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_file = logs_dir / f"debug_{timestamp}.log"
    file_name = logs_dir / f"report_{timestamp}.html"

    logging.basicConfig(
        level=logging.DEBUG,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        filename=log_file,
        filemode="w",
    )

    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(
        logging.Formatter(
            "%(asctime)s [%(levelname)s] %(name)s: %(message)s", "%Y-%m-%d %H:%M:%S"
        )
    )
    logging.getLogger().addHandler(console_handler)

    config.option.log_file = str(log_file)
    config.option.htmlpath = str(file_name)


def pytest_addoption(parser):
    parser.addoption(
        "--env", action="store", default=None, help="Environment to run tests against"
    )
    parser.addoption(
        "--mock-client",
        action="store_true",
        default=False,
        help="Use MockAsyncClient instead of real AsyncClient",
    )

@pytest.fixture(scope="function")
def use_mock(request):
    return request.config.getoption("--mock-client")


@pytest.fixture(scope="session")
def config(pytestconfig):
    env = pytestconfig.getoption("env")
    return config_loader.load(env)


@pytest_asyncio.fixture(scope="function")
async def client(request, config, use_mock):
    """
    Provides an authenticated AsyncClient for tests.
    Handles token fetch and cleanup automatically.
    """

    if use_mock:
        logging.info("Using MockAsyncClient for tests")
        mock = MockAsyncClient()
        yield mock
        await mock.close()
    else:
        logging.info("Using real AsyncClient for tests")
        c = AsyncClient(
            base_url=config["base_url"],
            token_url=config["token_url"],
            username=config["username"],
            password=config["password"],
            client_id=config["client_id"],
            client_secret=config["client_secret"],
            base_delay=config.get("base_delay", 0.5),
        )

        await c.auth.get_token()

        c.client.headers.update({"Accept-Language": "EN"})

        try:
            yield c
        finally:
            try:
                await c.close()
            except RuntimeError as e:
                if "Event loop is closed" not in str(e):
                    raise
