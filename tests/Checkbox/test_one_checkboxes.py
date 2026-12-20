from playwright.sync_api import Page, expect
from pages.single_ui_elements_page import SingleUiElements
from pages.checkbox_page import CheckBox

def test_open_single_checkbox_page(page: Page):
    checkbox_page = CheckBox(page)
    SingleUiElements(page).open_checkbox_on_single_ui_elements()
    checkbox_page.open_checkboxes_page()
    checkbox_page.open_single_checkbox_page()

def test_expect_count_checkboxes(page: Page):
    checkbox_page = CheckBox(page)
    SingleUiElements(page).open_checkbox_on_single_ui_elements()
    checkbox_page.expect_count_single_checkbox()

def test_click_and_expect_single_checkbox(page: Page):
    checkbox_page = CheckBox(page)
    SingleUiElements(page).open_checkbox_on_single_ui_elements()
    checkbox_page.expect_submit_enabled()
    checkbox_page.click_and_expect_single_checkbox()

def test_single_checkbox_expect_name(page: Page ):
    name_checkboxes = "Select me or not"
    checkbox_page = CheckBox(page)
    SingleUiElements(page).open_checkbox_on_single_ui_elements()
    checkbox_page.click_checkboxes(name_checkboxes)
    checkbox_page.click_submit()
    checkbox_page.expect_result_text(name_checkboxes)

def test_single_checkbox_expect_without_click_checkbox(page: Page ):
    checkbox_page = CheckBox(page)
    SingleUiElements(page).open_checkbox_on_single_ui_elements()
    checkbox_page.click_submit()
    checkbox_page.expect_result_text_hidden()







