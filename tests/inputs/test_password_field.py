import pytest
from playwright.sync_api import Page, expect
from helpers.navigation import open_password_field
from data.constants import VALID_PASSWORDS, INVALID_PASSWORDS

def test_link_password_field(page: Page):
    """Тест находит заглавие поля раздела Password"""
    open_password_field(page)
    expect(page.locator("#div_id_password")).to_contain_text("Password")

@pytest.mark.parametrize("password", VALID_PASSWORDS)

def test_password_field_accepts_valid_password(page: Page,password: str):
    """Поле принимает и отправляет валидный пароль"""
    open_password_field(page)
    page.get_by_label("Password").fill(password)
    page.keyboard.press("Enter")
    expect(page.locator("#result-text").get_by_text(password)).to_be_visible()

@pytest.mark.parametrize("password, test_password_error", INVALID_PASSWORDS)

def test_password_field_accepts_invalid_password(page: Page,password: str, test_password_error: str):
    """Поле не отправляет невалидный пароль"""
    open_password_field(page)
    page.get_by_label("Password").fill(password)
    page.keyboard.press("Enter")
    expect(page.locator("#div_id_password .invalid-feedback")).to_have_text(test_password_error)

def test_empty_password(page: Page):
    """Поле и отправляет ввод пустого пароля"""
    open_password_field(page)
    input_field = page.get_by_label("Password")
    input_field.fill("")
    page.keyboard.press("Enter")
    expect(input_field).to_have_value("")
    expect(page.locator("#result-text")).to_be_hidden()