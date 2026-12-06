import allure
import pytest
from dotenv import load_dotenv
import os
import random
from faker import Faker

load_dotenv()

from pages.base_page import BasePage
from pages.login_page import LoginPage

@pytest.fixture
def base_page(page):
    return BasePage(page)

@pytest.fixture
def login_page(page):
    return LoginPage(page)

@pytest.fixture
def generated():
    """Values generated from {{placeholders}} in the current scenario."""
    return {}

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {**browser_context_args, "viewport": {"width": 1366, "height": 768}}

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page:
            allure.attach(
                page.screenshot(full_page=True),
                name="failure-screenshot",
                attachment_type=allure.attachment_type.PNG,
            )

def pytest_configure(config):
    seed = int(os.getenv("FAKER_SEED", random.randint(1, 999_999)))
    config._faker_seed = seed
    Faker.seed(seed)
    random.seed(seed)

def pytest_report_header(config):
    return f"FAKER_SEED={config._faker_seed}"
