from playwright.sync_api import Page, expect
from pytest_playwright.pytest_playwright import page
import allure

class ButtonsPage:
    def __init__(self, page: Page):
        self.page = page

                            # ---buttons---

    # --- Локаторы ---
    @property
    def button_locator(self):
        return self.page.locator("#submit-id-submit")

    # --- ДЕЙСТВИЯ ---

    @allure.step("Открыть раздел Simple button")

    def open_simple_button_page(self):
        self.open_buttons("Simple button").click()

    @allure.step("Клик по основной кнопке")
    def click_button_locator(self):
        self.button_locator.click()

    @allure.step("Проверка результат клика по кнопке")
    def expect_result_button(self):
        expect(self.result_text_button).to_have_text("Submitted")

    @allure.step("Проверка имени кнопки Click")
    def expect_name_button(self):
        expect(self.button_locator).to_have_value("Click")


                            # ---disabled_buttons---

    # --- Локаторы ---

    def open_buttons(self, name: str):
        return self.page.get_by_role("link", name=name)

    def option_by_value(self, value: str):
        return self.page.locator(f"option[value='{value}']")

    @property
    def select_state (self):
        return self.page.locator("#id_select_state")

    @property
    def submit_button(self):
        return self.page.locator("#submit-id-submit")

    @property
    def result_text_button(self):
        return self.page.locator("#result-text")

    # --- ДЕЙСТВИЯ ---
    @allure.step("Открыть раздел Disabled ")
    def open_disabled_button_page(self):
        self.open_buttons("Disabled").click()

    @allure.step("Открыть раздел Looks like a button ")
    def click_looks_like_button(self):
        self.open_buttons("Looks like a button").click()

    @allure.step("Клик на поле с выбором")
    def click_select_state(self):
        self.select_state.click()

    @allure.step("Проверка состояния по дефолту")
    def select_state_by_default(self):
        expect(self.option_by_value("disabled")).to_have_text("Disabled")
        self.submit_button.click(force=True)
        expect(self.result_text_button).to_be_hidden()

    @allure.step("Клик по кнопке")
    def click_submit_button(self):
        expect(self.option_by_value("enabled")).to_have_text("Enabled")
        self.submit_button.click(force=True)

    @allure.step("Проверка результата клика")
    def check_result_text_button(self):
        expect(self.result_text_button).to_have_text("Submitted")

    @allure.step("Выбора опции enabled ")
    def select_state_enabled(self):
        self.select_state.select_option(value="enabled")
        expect(self.select_state).to_have_value("enabled")

    @allure.step("Выбора опции disabled ")
    def select_state_disabled(self):
        self.select_state.select_option(value="disabled")
        expect(self.select_state).to_have_value("disabled")















