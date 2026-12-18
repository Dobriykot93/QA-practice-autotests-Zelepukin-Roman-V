import pytest
from playwright.sync_api import Page, expect
from helpers.navigation import open_inputs_page
from data.constants import VALID_SYMBOLS, INVALID_SYMBOLS

def test_link_input_page(page: Page):
    open_inputs_page(page)
    page.get_by_label("Text string").fill("Hello_Test-123")
    expect(page.get_by_label("Text string")).to_have_value("Hello_Test-123")

def test_enter_input_page(page: Page):
    open_inputs_page(page)
    page.get_by_label("Text string").fill("Hello_Test-123")
    page.keyboard.press("Enter")
    expect(page.locator("#result-text").get_by_text("Hello_Test-123")).to_be_visible()

@pytest.mark.parametrize("symbols", VALID_SYMBOLS)

def test_value_valid_symbols(page: Page, symbols: str):
    """Поле принимает валидный текст"""
    open_inputs_page(page)
    input_field_symbols = page.get_by_label("Text string")
    input_field_symbols.fill(symbols)
    expect(input_field_symbols).to_have_value(symbols)

@pytest.mark.parametrize("symbols", VALID_SYMBOLS)

def test_enter_text_field_valid_symbols(page: Page, symbols: str):
    """Поле принимает и отправляет валидный текст"""
    open_inputs_page(page)
    input_field_symbols = page.get_by_label("Text string")
    input_field_symbols.fill(symbols)
    page.keyboard.press("Enter")
    expect(page.locator("#result-text").get_by_text(symbols)).to_be_visible()

@pytest.mark.parametrize("symbols, test_error", INVALID_SYMBOLS)

def test_enter_text_field_invalid_symbols(page: Page, symbols: str, test_error: str):
    """Поле не принимает невалидный текст"""
    open_inputs_page(page)
    input_field_symbols = page.get_by_label("Text string")
    input_field_symbols.fill(symbols)
    page.keyboard.press("Enter")
    expect(page.locator("#div_id_text_string .invalid-feedback")).to_have_text(test_error)

def test_enter_text_field_empty_input(page: Page):
    """Поле не принимает ввод пустого текста"""
    open_inputs_page(page)
    input_field = page.get_by_label("Text string")
    input_field.fill("")
    page.keyboard.press("Enter")
    expect(input_field).to_have_value("")
    expect(page.locator("#result-text")).to_be_hidden()

