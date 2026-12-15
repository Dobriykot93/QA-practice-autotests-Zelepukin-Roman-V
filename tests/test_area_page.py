import pytest
from playwright.sync_api import Page, expect
from data.constants_data import VALID_SYMBOLS, INVALID_SYMBOLS, VALID_EMAILS, INVALID_EMAILS,VALID_PASSWORDS, INVALID_PASSWORDS

def test_check_of_header(page: Page):
    expect(page).to_have_title("Home Page | QA Practice")

@pytest.mark.parametrize("tree_menu_element", ["Inputs", "Buttons", "Checkbox", "Select", "New tab",
        "Text area", "Alerts", "Drag and Drop", "Iframes", "Pop-Up"])

def test_open_tree_menu(page: Page,click_on_single_ui_elements, tree_menu_element):
    expect(page.locator("#sidebar").get_by_role("link", name=tree_menu_element, exact=True)).to_be_visible()

    # input

def test_link_input_page(page: Page, click_on_single_ui_elements, click_on_input_field, input_field_filled):
    expect(input_field_filled).to_have_value("Hello_Test-123")

def test_enter_input_page(page: Page, click_on_single_ui_elements, click_on_input_field, input_field_filled):
    page.keyboard.press("Enter")
    expect(page.locator("#result-text").get_by_text("Hello_Test-123")).to_be_visible()

@pytest.mark.parametrize("symbols", VALID_SYMBOLS)

def test_value_valid_symbols(page: Page, click_on_single_ui_elements, click_on_input_field, symbols: str):
    input_field_symbols = page.get_by_label("Text string")
    input_field_symbols.fill(symbols)
    expect(input_field_symbols).to_have_value(symbols)

@pytest.mark.parametrize("symbols", VALID_SYMBOLS)

def test_enter_valid_symbols(page: Page, click_on_single_ui_elements, click_on_input_field, symbols: str):
    input_field_symbols = page.get_by_label("Text string")
    input_field_symbols.fill(symbols)
    page.keyboard.press("Enter")
    expect(page.locator("#result-text").get_by_text(symbols)).to_be_visible()

@pytest.mark.parametrize("symbols, test_error", INVALID_SYMBOLS)

def test_enter_invalid_symbols(page: Page, click_on_single_ui_elements, click_on_input_field, symbols: str, test_error: str):
    input_field_symbols = page.get_by_label("Text string")
    input_field_symbols.fill(symbols)
    page.keyboard.press("Enter")
    expect(page.locator("#div_id_text_string .invalid-feedback")).to_have_text(test_error)

def test_empty_input(page: Page, click_on_single_ui_elements, click_on_input_field):
    input_field = page.get_by_label("Text string")
    input_field.fill("")
    page.keyboard.press("Enter")
    expect(input_field).to_have_value("")
    expect(page.locator("#result-text")).to_be_hidden()


        # email field

def test_link_email_field(page: Page, open_email_field):
    expect(page.locator("#div_id_email")).to_contain_text("Email")

@pytest.mark.parametrize("email", VALID_EMAILS)

def test_valid_email(page: Page, open_email_field,email: str):
    page.get_by_label("email").fill(email)
    page.keyboard.press("Enter")
    expect(page.locator("#result-text").get_by_text(email)).to_be_visible()

@pytest.mark.parametrize("email, test_email_error", INVALID_EMAILS)

def test_invalid_email(page: Page, open_email_field,email: str, test_email_error: str):
    page.get_by_label("email").fill(email)
    page.keyboard.press("Enter")
    expect(page.locator("#div_id_email .invalid-feedback")).to_have_text(test_email_error)

def test_empty_email(page: Page, open_email_field):
    input_field = page.get_by_label("Email")
    input_field.fill("")
    page.keyboard.press("Enter")
    expect(input_field).to_have_value("")
    expect(page.locator("#result-text")).to_be_hidden()

          #password field

def test_link_password_field(page: Page, click_on_single_ui_elements,click_on_input_field):
    page.get_by_role("link", name="Password field").click()
    expect(page.locator("#div_id_password")).to_contain_text("Password")

@pytest.mark.parametrize("password", VALID_PASSWORDS)

def test_valid_password(page: Page, click_on_single_ui_elements,click_on_input_field,password: str):
    page.get_by_role("link", name="Password field").click()
    page.get_by_label("Password").fill(password)
    page.keyboard.press("Enter")
    expect(page.locator("#result-text").get_by_text(password)).to_be_visible()

@pytest.mark.parametrize("password, test_password_error", INVALID_PASSWORDS)

def test_invalid_password(page: Page, click_on_single_ui_elements,click_on_input_field,password: str, test_password_error: str):
    page.get_by_role("link", name="Password field").click()
    page.get_by_label("Password").fill(password)
    page.keyboard.press("Enter")
    expect(page.locator("#div_id_password .invalid-feedback")).to_have_text(test_password_error)

def test_empty_password(page: Page, click_on_single_ui_elements, click_on_input_field):
    page.get_by_role("link", name="Password field").click()
    input_field = page.get_by_label("Password")
    input_field.fill("")
    page.keyboard.press("Enter")
    expect(input_field).to_have_value("")
    expect(page.locator("#result-text")).to_be_hidden()
















