from playwright.sync_api import Page, expect
from pages.single_ui_elements_page import SingleUiElements
from pages.buttons_page import ButtonsPage

# ---disabled_buttons---

def test_disabled_button_page(page: Page):
    SingleUiElements(page).open_buttons_on_single_ui_elements()
    ButtonsPage(page).click_disabled_button()

def test_select_state(page: Page):
    buttons_page = ButtonsPage(page)
    SingleUiElements(page).open_buttons_on_single_ui_elements()
    buttons_page.click_disabled_button()
    buttons_page.click_select_state()

    #Кнопка отключена по умолчанию.
def test_select_state_by_default(page: Page):
    buttons_page = ButtonsPage(page)
    SingleUiElements(page).open_buttons_on_single_ui_elements()
    buttons_page.click_disabled_button()
    buttons_page.select_state_by_default()

    # Кнопка переключается на "enabled"
def test_select_state_enabled(page: Page):
    buttons_page = ButtonsPage(page)
    SingleUiElements(page).open_buttons_on_single_ui_elements()
    buttons_page.click_disabled_button()
    buttons_page.click_select_state()
    buttons_page.click_select_state_enabled()

    # Кнопка переключается на "disabled"
def test_select_state_disabled(page: Page):
    buttons_page = ButtonsPage(page)
    SingleUiElements(page).open_buttons_on_single_ui_elements()
    buttons_page.click_disabled_button()
    buttons_page.click_select_state()
    buttons_page.click_select_state_disabled()

def test_submit_button_enabled(page: Page):
    buttons_page = ButtonsPage(page)
    SingleUiElements(page).open_buttons_on_single_ui_elements()
    buttons_page.click_disabled_button()
    buttons_page.click_select_state()
    buttons_page.click_select_state_enabled()
    buttons_page.click_submit_button()





