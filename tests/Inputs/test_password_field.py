import pytest
from playwright.sync_api import Page, expect
from pages.single_ui_elements_page import SingleUiElements
from data.constants import VALID_PASSWORDS, INVALID_PASSWORDS
from pages.password_page import PasswordPage
import allure


pytestmark = [
    allure.parent_suite("Single UI Elements"),
    allure.suite("Inputs — Поле для пароля"),
    allure.feature("Single UI Elements"),
    allure.story("Inputs — Поле для пароля")
]

@allure.title("Проверка заглавия поля раздела Password ")
def test_text_title_password_field(page: Page):
    SingleUiElements(page).open_section_single_ui_elements("Inputs")
    inputs_page = PasswordPage(page)
    inputs_page.open_password_field()
    inputs_page.check_text_title("Password")


@pytest.mark.parametrize("password", VALID_PASSWORDS)
@allure.title("Проверка поля с валидными значениями")
def test_password_field_accepts_valid_password(page: Page,password: str):
    SingleUiElements(page).open_section_single_ui_elements("Inputs")
    inputs_page = PasswordPage(page)
    inputs_page.open_password_field()
    inputs_page.fill_password_field(password)
    inputs_page.submit_by_enter()
    inputs_page.check_result_text_password(password)

@pytest.mark.parametrize("password, test_password_error", INVALID_PASSWORDS)
@allure.title("Проверка поля с невалидными значениями")
def test_password_field_accepts_invalid_password(page: Page,password: str, test_password_error: str):
    SingleUiElements(page).open_section_single_ui_elements("Inputs")
    inputs_page = PasswordPage(page)
    inputs_page.open_password_field()
    inputs_page.fill_password_field(password)
    inputs_page.submit_by_enter()
    inputs_page.check_invalid_feedback(test_password_error)

@allure.title("Проверка поля с пустым значением")
def test_empty_password(page: Page):
    SingleUiElements(page).open_section_single_ui_elements("Inputs")
    inputs_page = PasswordPage(page)
    inputs_page.open_password_field()
    inputs_page.fill_password_field("")
    inputs_page.submit_by_enter()
    inputs_page.check_text_value("")
    inputs_page.check_result_hidden()