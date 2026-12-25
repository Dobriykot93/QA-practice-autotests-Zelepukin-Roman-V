from playwright.sync_api import Page, expect
from pages.single_ui_elements_page import SingleUiElements
from pages.buttons_page import ButtonsPage
import allure

pytestmark = [
    allure.parent_suite("Single UI Elements"),
    allure.suite("Buttons - кнопка с блокировкой"),
    allure.feature("Single UI Elements"),
    allure.story("Buttons - кнопка с блокировкой")
]

# ---disabled_buttons---

@allure.title("Проверка выбора раздела disabled ")
def test_disabled_button_page(page: Page):
    SingleUiElements(page).open_buttons_on_single_ui_elements()
    ButtonsPage(page).open_disabled_button_page()

@allure.title("Проверка кликабельности выборки")
def test_select_state(page: Page):
    buttons_page = ButtonsPage(page)
    SingleUiElements(page).open_buttons_on_single_ui_elements()
    buttons_page.open_disabled_button_page()
    buttons_page.click_select_state()

@allure.title("Кнопка отключена по умолчанию")
def test_select_state_by_default(page: Page):
    buttons_page = ButtonsPage(page)
    SingleUiElements(page).open_buttons_on_single_ui_elements()
    buttons_page.open_disabled_button_page()
    buttons_page.select_state_by_default()

@allure.title("Кнопка переключается на enabled")
def test_select_state_enabled(page: Page):
    buttons_page = ButtonsPage(page)
    SingleUiElements(page).open_buttons_on_single_ui_elements()
    buttons_page.open_disabled_button_page()
    buttons_page.click_select_state()
    buttons_page.select_state_disabled()

@allure.title("Кнопка переключается на disabled")
def test_select_state_disabled(page: Page):
    buttons_page = ButtonsPage(page)
    SingleUiElements(page).open_buttons_on_single_ui_elements()
    buttons_page.open_disabled_button_page()
    buttons_page.click_select_state()
    buttons_page.select_state_disabled()

@allure.title("Проверка результат enabled")
def test_submit_button_enabled(page: Page):
    buttons_page = ButtonsPage(page)
    SingleUiElements(page).open_buttons_on_single_ui_elements()
    buttons_page.open_disabled_button_page()
    buttons_page.click_select_state()
    buttons_page.select_state_enabled()
    buttons_page.click_submit_button()
    buttons_page.check_result_text_button()





