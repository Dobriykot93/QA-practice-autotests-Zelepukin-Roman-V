from playwright.sync_api import Page, expect
from pages.single_ui_elements_page import SingleUiElements
from pages.buttons_page import ButtonsPage

    # Проверка раздела и названия кнопки
def test_button_page(page: Page):
    buttons_page = ButtonsPage(page)
    SingleUiElements(page).open_buttons_on_single_ui_elements()
    buttons_page.click_disabled_button() # переключение на раздел disabled
    buttons_page.open_simple_button_page() # проверка, что кнопка simple_button работает
    buttons_page.expect_name_button()

    #Проверка клика и результата
def test_click_button_result(page: Page):
    buttons_page = ButtonsPage(page)
    SingleUiElements(page).open_buttons_on_single_ui_elements()
    buttons_page.click_button_locator()
    buttons_page.expect_result_button()