import pytest
from playwright.sync_api import Page
from pages.inputs_page import InputsPage
from pages.single_ui_elements_page import SingleUiElements
from data.constants import VALID_SYMBOLS, INVALID_SYMBOLS
import allure

# Применяется ко ВСЕМ тестам в этом файле
pytestmark = [
    allure.parent_suite("Single UI Elements"),
    allure.suite("Inputs — Текстовое поле"),
    allure.feature("Single UI Elements"),
    allure.story("Inputs — Текстовое поле"),
]

@allure.title("Проверка перехода в раздел Inputs ")
def test_link_input_page(page: Page):
    SingleUiElements(page).open_section_single_ui_elements("Inputs")
    inputs_page = InputsPage(page)
    inputs_page.open_email_field()
    inputs_page.open_inputs_text() #Проверяем что кнопка переключения раздела работает, которая является по умолчанию

@allure.title("Проверка возможности ввода текста в поле")
def test_expect_input_to_have_value(page: Page):
    SingleUiElements(page).open_section_single_ui_elements("Inputs")
    inputs_page = InputsPage(page)
    inputs_page.fill_text_string("Hello_Test-123")
    inputs_page.check_text_value("Hello_Test-123")

@allure.title("Проверка возможности ввода и результата текста в поле")
def test_expect_result_input(page: Page):
    SingleUiElements(page).open_section_single_ui_elements("Inputs")
    inputs_page = InputsPage(page)
    inputs_page.fill_text_string("Hello_Test-123")
    inputs_page.submit_by_enter()
    inputs_page.check_result_text("Hello_Test-123")

@pytest.mark.parametrize("valid_symbols", VALID_SYMBOLS)
@allure.title("Поле принимает валидный текст: «{valid_symbols}»")
def test_text_string_accepts_valid_symbols(page: Page, valid_symbols: str):
    """Поле принимает валидный текст"""
    SingleUiElements(page).open_section_single_ui_elements("Inputs")
    inputs_page = InputsPage(page)
    inputs_page.fill_text_string(valid_symbols) #тут просто проверка, что текст поле принимает
    inputs_page.check_text_value(valid_symbols)

@pytest.mark.parametrize("valid_symbols", VALID_SYMBOLS)
@allure.title("Отправка валидного текста по Enter: «{valid_symbols}»")
def test_enter_text_field_valid_symbols(page: Page, valid_symbols: str):
    """Поле принимает и отправляет валидный текст"""
    SingleUiElements(page).open_section_single_ui_elements("Inputs")
    inputs_page = InputsPage(page)
    inputs_page.fill_text_string(valid_symbols)
    inputs_page.submit_by_enter()
    inputs_page.check_result_text(valid_symbols)

@pytest.mark.parametrize("invalid_symbols, test_error", INVALID_SYMBOLS)
@allure.title("Отправка валидного текста по Enter: «{invalid_symbols}»")
def test_enter_text_field_invalid_symbols(page: Page, invalid_symbols: str, test_error: str):
    """Поле не принимает невалидный текст"""
    SingleUiElements(page).open_section_single_ui_elements("Inputs")
    inputs_page = InputsPage(page)
    inputs_page.fill_text_string(invalid_symbols)
    inputs_page.submit_by_enter()
    inputs_page.check_invalid_feedback(test_error)

@allure.title("Поле не отправляет пустой текст")
def test_enter_text_field_empty_input(page: Page):
    """Поле не принимает ввод пустого текста"""
    SingleUiElements(page).open_section_single_ui_elements("Inputs")
    inputs_page = InputsPage(page)
    inputs_page.fill_text_string("")
    inputs_page.submit_by_enter()
    inputs_page.check_text_value("")
    inputs_page.check_result_hidden()

