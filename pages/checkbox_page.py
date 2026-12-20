from playwright.sync_api import Page, expect
from pytest_playwright.pytest_playwright import page


class CheckBox:
    def __init__(self, page: Page):
        self.page = page

    # --- Локаторы ---

    def checkbox_page(self, name: str):
        return self.page.get_by_role("link", name=name)

    @property
    def checkboxes_locator(self):
        return self.page.get_by_role("checkbox")

    def checkbox_locator_by_name(self, name: str):
        return self.page.get_by_role("checkbox", name=name, exact=True)

    @property
    def submit_button(self):
        return self.page.locator("#submit-id-submit")

    @property
    def result_text_button(self):
        return self.page.locator("#result-text")


    # --- ДЕЙСТВИЯ ONE checkbox ---

    def open_single_checkbox_page(self):
        self.checkbox_page("Single checkbox").click()

    def expect_count_single_checkbox(self):
        expect(self.checkboxes_locator).to_have_count(1)

    def click_and_expect_single_checkbox(self ):
        self.checkbox_locator_by_name("Select me or not").click()
        expect(self.checkbox_locator_by_name("Select me or not")).to_be_checked()
    
    # --- ДЕЙСТВИЯ MULTI checkbox ---

    def open_checkboxes_page(self):
        self.checkbox_page("Checkboxes").click()

    def expect_count_checkboxes(self):
        expect(self.checkboxes_locator).to_have_count(3)

    def expect_checkboxes_name(self, name: str):
        expect(self.checkbox_locator_by_name(name)).to_be_visible()

    def click_and_expect_checkboxes(self, name: str):
        self.checkbox_locator_by_name(name).click()
        expect(self.checkbox_locator_by_name(name)).to_be_checked()

    def click_checkboxes(self, name: str):
        self.checkbox_locator_by_name(name).click()

    def multi_click_checkboxes(self, names: list[str]):
        for name in names:
            self.checkbox_locator_by_name(name).click()

    def click_submit(self):
        self.submit_button.click()

    def expect_submit_enabled(self):
        expect(self.submit_button).to_be_enabled()

    def expect_result_text_hidden(self):
        expect(self.result_text_button).to_be_hidden()

    def expect_result_text(self, name: str):
        expect(self.result_text_button).to_have_text(name.lower())

    def expect_multi_result_text(self, names: list[str]):
        expected_text = ", ".join(item.lower() for item in names)
        expect(self.result_text_button).to_contain_text(expected_text)