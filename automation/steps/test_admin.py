from pytest_bdd import scenarios, given
from steps.common_steps import *

scenarios("create_pg.feature")
@given("the user is logged in as an owner")
def logged_in_owner(login_page):
    login_page.open()
    login_page.login(os.environ["ADMIN_EMAIL"], os.environ["ADMIN_PASSWORD"])
    login_page.expect_text_visible("Dashboard")
