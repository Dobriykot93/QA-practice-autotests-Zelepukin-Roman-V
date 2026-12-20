from playwright.sync_api import Page, expect
from pytest_playwright.pytest_playwright import page


class ButtonsPage:
    def __init__(self, page: Page):
        self.page = page

                            # ---buttons---

    # --- Локаторы ---
    @property
    def button_locator(self):
        return self.page.locator("#submit-id-submit")

    # --- ДЕЙСТВИЯ ---

    def open_simple_button_page(self):
        self.open_buttons("Simple button").click()

    def click_button_locator(self):
        self.button_locator.click()

    def expect_result_button(self):
        expect(self.result_text_button).to_have_text("Submitted")

    def expect_name_button(self):
        expect(self.button_locator).to_have_value("Click")


                            # ---disabled_buttons---

    # --- Локаторы ---

    def open_buttons(self, name: str):
        return self.page.get_by_role("link", name=name)

    def option_by_value(self, value: str):
        return self.page.locator(f"option[value='{value}']")

    @property
    def select_state (self):
        return self.page.locator("#id_select_state")

    @property
    def submit_button(self):
        return self.page.locator("#submit-id-submit")

    @property
    def result_text_button(self):
        return self.page.locator("#result-text")

    # --- ДЕЙСТВИЯ ---

    def click_disabled_button(self):
        self.open_buttons("Disabled").click()

    def click_looks_like_button(self):
        self.open_buttons("Looks like a button").click()

    def click_select_state(self):
        self.select_state.click()

    def select_state_by_default(self):
        expect(self.option_by_value("disabled")).to_have_text("Disabled")
        self.submit_button.click(force=True)
        expect(self.result_text_button).to_be_hidden()

    def click_submit_button(self):
        expect(self.option_by_value("enabled")).to_have_text("Enabled")
        self.submit_button.click(force=True)
        expect(self.result_text_button).to_have_text("Submitted")

    def click_select_state_enabled(self):
        self.select_state.select_option(value="enabled")
        expect(self.select_state).to_have_value("enabled")

    def click_select_state_disabled(self):
        self.select_state.select_option(value="disabled")
        expect(self.select_state).to_have_value("disabled")















