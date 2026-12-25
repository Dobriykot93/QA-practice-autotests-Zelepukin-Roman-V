from playwright.sync_api import Page, expect
from pages.single_ui_elements_page import SingleUiElements
from pages.buttons_page import ButtonsPage

import allure

pytestmark = [
    allure.parent_suite("Single UI Elements"),
    allure.suite("Buttons - простая кнопка"),
    allure.feature("Single UI Elements"),
    allure.story("Buttons - простая кнопка")
]

@allure.title("Проверка раздела и названия кнопки")
def test_button_page(page: Page):
    buttons_page = ButtonsPage(page)
    SingleUiElements(page).open_buttons_on_single_ui_elements()
    buttons_page.open_disabled_button_page() # переключение на раздел disabled
    buttons_page.open_simple_button_page() # проверка, что кнопка simple_button работает из-за режима "по умолчанию"
    buttons_page.expect_name_button()

@allure.title("Проверка клика и результата")
def test_click_button_result(page: Page):
    buttons_page = ButtonsPage(page)
    SingleUiElements(page).open_buttons_on_single_ui_elements()
    buttons_page.click_button_locator()
    buttons_page.expect_result_button()