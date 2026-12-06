from pages.base_page import BasePage

class LoginPage(BasePage):
    URL = "/login"

    def open(self):
        self.goto(self.URL)

    def login(self, email, password):
        self.fill("Email address", email)
        self.fill("Password", password)
        self.click_button("Sign in")
