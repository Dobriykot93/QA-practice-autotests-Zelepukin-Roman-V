from playwright.sync_api import Page,expect
import pytest

@pytest.fixture(autouse=True)
def open_web_site_qa(page: Page):
    page.goto("https://www.qa-practice.com/")

@pytest.fixture
def click_on_single_ui_elements(page: Page):
    page.get_by_text('Single UI Elements').click()

@pytest.fixture
def click_on_input_field(page: Page, click_on_single_ui_elements):
    page.get_by_role("link", name="Inputs").click()
    expect(page.get_by_role("heading", name="Input field")).to_be_visible()

@pytest.fixture
def input_field_filled(page: Page, click_on_single_ui_elements, click_on_input_field):
    input_field = page.get_by_label("Text string")
    input_field.fill("Hello_Test-123")
    return input_field

@pytest.fixture
def open_email_field(page: Page, click_on_single_ui_elements,click_on_input_field,):
    page.get_by_role("link", name="Email field").click()
    #return page