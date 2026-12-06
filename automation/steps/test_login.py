from pytest_bdd import scenarios, given
from steps.common_steps import *

scenarios("login.feature")

@given("the user is on login page")
def open_login_page(login_page):
    login_page.open()
