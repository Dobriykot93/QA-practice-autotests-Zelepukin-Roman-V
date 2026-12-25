import pytest
from playwright.sync_api import Page, expect
from pages.email_page import EmailPage
from pages.single_ui_elements_page import SingleUiElements
from data.constants import VALID_EMAILS, INVALID_EMAILS
import allure

pytestmark = [
    allure.parent_suite("Single UI Elements"),
    allure.suite("Inputs — Поле для почты"),
    allure.feature("Single UI Elements"),
    allure.story("Inputs — Поле для почты")
]
@allure.title("Проверка заглавия поля раздела Email")

def test_email_field(page: Page):
    SingleUiElements(page).open_section_single_ui_elements("Inputs")
    inputs_page = EmailPage(page)
    inputs_page.open_email_field()
    inputs_page.check_email_title("Email")


@allure.title("Поле принимает и отправляет валидный email")
@pytest.mark.parametrize("email", VALID_EMAILS)

def test_email_field_accepts_valid_email(page: Page,email: str):
    SingleUiElements(page).open_section_single_ui_elements("Inputs")
    inputs_page = EmailPage(page)
    inputs_page.open_email_field()
    inputs_page.fill_email_field(email)
    inputs_page.submit_by_enter()
    inputs_page.check_result_text_email(email)

@pytest.mark.parametrize("email, test_email_error", INVALID_EMAILS)
@allure.title("Проверка поля с невалидными значениями")

def test_email_field_accepts_invalid_email(page: Page,email: str, test_email_error: str):
    SingleUiElements(page).open_section_single_ui_elements("Inputs")
    inputs_page = EmailPage(page)
    inputs_page.open_email_field()
    inputs_page.fill_email_field(email)
    inputs_page.submit_by_enter()
    inputs_page.check_invalid_feedback(test_email_error)

@allure.title("Проверка поля с пустым значением")

def test_empty_email(page: Page):
    SingleUiElements(page).open_section_single_ui_elements("Inputs")
    inputs_page = EmailPage(page)
    inputs_page.open_email_field()
    inputs_page.fill_email_field("")
    inputs_page.submit_by_enter()
    inputs_page.check_email_fild_value("")
    inputs_page.check_result_hidden()