import pytest
from playwright.sync_api import Page, expect
from helpers.navigation import open_email_field
from data.constants import VALID_EMAILS, INVALID_EMAILS

def test_email_field(page: Page):
    """Тест находит заглавие раздела Email"""
    open_email_field(page)
    expect(page.locator("#div_id_email")).to_contain_text("Email")

@pytest.mark.parametrize("email", VALID_EMAILS)

def test_email_field_accepts_valid_email(page: Page,email: str):
    """Поле принимает и отправляет валидный email"""
    open_email_field(page)
    page.get_by_label("email").fill(email)
    page.keyboard.press("Enter")
    expect(page.locator("#result-text").get_by_text(email)).to_be_visible()

@pytest.mark.parametrize("email, test_email_error", INVALID_EMAILS)

def test_email_field_accepts_invalid_email(page: Page,email: str, test_email_error: str):
    """Поле не отправляет невалидный email"""
    open_email_field(page)
    page.get_by_label("email").fill(email)
    page.keyboard.press("Enter")
    expect(page.locator("#div_id_email .invalid-feedback")).to_have_text(test_email_error)

def test_empty_email(page: Page):
    """Поле и отправляет пустой email"""
    open_email_field(page)
    input_field = page.get_by_label("Email")
    input_field.fill("")
    page.keyboard.press("Enter")
    expect(input_field).to_have_value("")
    expect(page.locator("#result-text")).to_be_hidden()