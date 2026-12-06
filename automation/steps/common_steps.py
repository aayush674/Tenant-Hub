from pytest_bdd import when, then, parsers
import re
import os
from data.data_factory import generate

@when(parsers.parse('the user fills "{value}" on "{field}"'))
def fill_field(base_page, generated, value, field):
    def replace(match):
        key = match.group(1)
        generated[key] = generate(key)
        return generated[key]

    clean_value = re.compile(r"\{\{(.+?)\}\}").sub(replace, value)
    base_page.fill(field, clean_value)

@then(parsers.parse('the stored "{key}" should be visible'))
def stored_value_visible(base_page, generated, key):
    if key not in generated:
        raise KeyError(
            f'No stored value for "{key}". Was "{{{{{key}}}}}" filled earlier in the scenario?'
        )
    base_page.expect_exact_text_visible(generated[key])

@when(parsers.parse('the user clicks on "{name}"'))
def click_element(base_page, name):
    base_page.click_button(name)

@then(parsers.parse('the text "{text}" should be visible'))
def text_visible(base_page, text):
    base_page.expect_text_visible(text)

@when(parsers.parse('the user logs in with email "{email}" and password "{password}"'))
def login_with_credentials(login_page, email, password):
    login_page.login(email, password)

@when(parsers.parse('the user logs in with valid credentials'))
def login_as_admin(login_page):
    login_page.login(os.environ["ADMIN_EMAIL"], os.environ["ADMIN_PASSWORD"])

@when(parsers.parse('the user clicks on "{name}" link'))
def click_link(base_page, name):
    base_page.click_link(name)

@then(parsers.parse('the button "{name}" should be disabled'))
def expect_buton_disabled(base_page, name):
    base_page.expect_button_disabled(name)
