from playwright.sync_api import Page, expect
from pages.single_ui_elements_page import SingleUiElements
from pages.checkbox_page import CheckBox
from data.constants import NAME_CHECKBOXES,MULTI_CHECKBOX_CASES
import pytest



# ---------- multi_checkboxes ----------------

def test_open_checkboxes_page(page: Page):
    checkbox_page = CheckBox(page)
    SingleUiElements(page).open_checkbox_on_single_ui_elements()
    checkbox_page.open_checkboxes_page()

def test_expect_count_checkboxes(page: Page):
    checkbox_page = CheckBox(page)
    SingleUiElements(page).open_checkbox_on_single_ui_elements()
    checkbox_page.open_checkboxes_page()
    checkbox_page.expect_count_checkboxes()

@pytest.mark.parametrize("name_checkboxes", NAME_CHECKBOXES )

def test_name_checkboxes(page: Page, name_checkboxes: str ):
    checkbox_page = CheckBox(page)
    SingleUiElements(page).open_checkbox_on_single_ui_elements()
    checkbox_page.open_checkboxes_page()
    checkbox_page.expect_checkboxes_name(name_checkboxes)

@pytest.mark.parametrize("name_checkboxes", NAME_CHECKBOXES )
def test_click_and_expect_checkboxes(page: Page, name_checkboxes: str ):
    checkbox_page = CheckBox(page)
    SingleUiElements(page).open_checkbox_on_single_ui_elements()
    checkbox_page.open_checkboxes_page()
    checkbox_page.click_and_expect_checkboxes(name_checkboxes)

def test_click_submit_without_checkboxes(page: Page):
    checkbox_page = CheckBox(page)
    SingleUiElements(page).open_checkbox_on_single_ui_elements()
    checkbox_page.open_checkboxes_page()
    checkbox_page.expect_submit_enabled()
    checkbox_page.click_submit()
    checkbox_page.expect_result_text_hidden()

@pytest.mark.parametrize("name_checkboxes", NAME_CHECKBOXES )
def test_click_submit_all_checkboxes(page: Page, name_checkboxes: str ):
    checkbox_page = CheckBox(page)
    SingleUiElements(page).open_checkbox_on_single_ui_elements()
    checkbox_page.open_checkboxes_page()
    checkbox_page.click_checkboxes(name_checkboxes)
    checkbox_page.click_submit()
    checkbox_page.expect_result_text(name_checkboxes)

@pytest.mark.parametrize("multi_name_checkboxes", MULTI_CHECKBOX_CASES )
def test_click_submit_multi_checkboxes(page: Page, multi_name_checkboxes: list[str] ):
    checkbox_page = CheckBox(page)
    SingleUiElements(page).open_checkbox_on_single_ui_elements()
    checkbox_page.open_checkboxes_page()
    checkbox_page.multi_click_checkboxes(multi_name_checkboxes)
    checkbox_page.click_submit()
    checkbox_page.expect_multi_result_text(multi_name_checkboxes)



