from playwright.sync_api import Page, Locator, expect

class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def goto(self, path: str = "/"):
        self.page.goto(path)

    def field(self, name: str) -> Locator:
        """Find an input by its label, falling back to its placeholder."""
        scope = self.page
        dialog = self.page.get_by_role("dialog")
        if dialog.count() > 0:
            scope = dialog
        return scope.get_by_label(name, exact = True).or_(self.page.get_by_placeholder(name, exact = True))

    def button(self, name: str) -> Locator:
        scope = self.page
        dialog = self.page.get_by_role("dialog")
        if dialog.count() > 0:
            scope = dialog
        return scope.get_by_role("button", name = name)

    def link(self, name: str) -> Locator:
        scope = self.page
        dialog = self.page.get_by_role("dialog")
        if dialog.count() > 0:
            scope = dialog
        return scope.get_by_role("link", name = name)


    # ---------- Actions -------------

    def fill(self, name: str, value: str):
        self.field(name).fill(value)

    def click_button(self, name: str):
        self.button(name).click()

    def click_link(self, name: str):
        self.link(name).click()

    # -------- Assertions ------------

    def expect_text_visible(self, text: str):
        expect(self.page.get_by_text(text).first).to_be_visible()

    def expect_exact_text_visible(self, text: str):
        expect(self.page.get_by_text(text, exact=True).first).to_be_visible()

    def expect_button_disabled(self, name):
        expect(self.button(name)).to_be_disabled()
