import json
import pytest
from playwright.sync_api import Playwright
from config.paths import get_testdata_file


def pytest_addoption(parser):
    parser.addoption(
        "--browserType", action="store", default="chrome", help="browser type be : chrome or firefox"
    )
    parser.addoption(
        "--env", action="store",default="qc", help="env be : qc , uat, and prod"
    )

@pytest.fixture(scope="session")
def env(request):
    return request.config.getoption("--env").lower()

@pytest.fixture(scope="session")
def get_test_data(env):
    with open(get_testdata_file(env)) as f:
        return json.load(f)

@pytest.fixture(scope="function")
def start_browser(playwright: Playwright, request):
    browser_type = request.config.getoption("--browserType")
    page = None
    if browser_type == "chrome":
        page = playwright.chromium.launch(headless=False).new_context().new_page()
    elif browser_type == "firefox":
        page = playwright.firefox.launch(headless=False).new_context().new_page()
    yield page
    page.close()


