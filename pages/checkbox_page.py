from playwright.sync_api import Page, expect
from pytest_playwright.pytest_playwright import page
import allure

class CheckBox:
    def __init__(self, page: Page):
        self.page = page

    # --- Локаторы ---

    def checkbox_page(self, name: str):
        return self.page.get_by_role("link", name=name)

    @property
    def checkboxes_locator(self):
        return self.page.get_by_role("checkbox")

    def checkbox_locator_by_name(self, name: str):
        return self.page.get_by_role("checkbox", name=name, exact=True)

    @property
    def submit_button(self):
        return self.page.locator("#submit-id-submit")

    @property
    def result_text_button(self):
        return self.page.locator("#result-text")


    # --- ДЕЙСТВИЯ ONE checkbox ---

    @allure.step("Открыть раздел Single checkbox")
    def open_single_checkbox_page(self):
        self.checkbox_page("Single checkbox").click()

    @allure.step("Проверка, что на странице 1 чекбокс")
    def expect_count_single_checkbox(self):
        expect(self.checkboxes_locator).to_have_count(1)

    @allure.step("Проверка, что чекбокс выбран")
    def click_and_expect_single_checkbox(self ):
        self.checkbox_locator_by_name("Select me or not").click()
        expect(self.checkbox_locator_by_name("Select me or not")).to_be_checked()
    
    # --- ДЕЙСТВИЯ MULTI checkbox ---
    @allure.step("Открыть раздел Checkboxes")
    def open_checkboxes_page(self):
        self.checkbox_page("Checkboxes").click()

    @allure.step("Проверка, что на странице 3 чекбокса")
    def expect_count_checkboxes(self):
        expect(self.checkboxes_locator).to_have_count(3)

    @allure.step("Проверка, что все чекбоксы имеются на странице")
    def expect_checkboxes_name(self, name: str):
        expect(self.checkbox_locator_by_name(name)).to_be_visible()

    @allure.step("Клик и проверка что чекбоксы выбраны")
    def click_and_expect_checkboxes(self, name: str):
        self.checkbox_locator_by_name(name).click()
        expect(self.checkbox_locator_by_name(name)).to_be_checked()

    @allure.step("Клик на чекбокс")
    def click_checkboxes(self, name: str):
        self.checkbox_locator_by_name(name).click()

    @allure.step("Клик нескольких чекбоксов")
    def multi_click_checkboxes(self, names: list[str]):
        for name in names:
            self.checkbox_locator_by_name(name).click()

    @allure.step("Клик по основной кнопке")
    def click_submit(self):
        self.submit_button.click()

    @allure.step("Проверка, что кнопка работает")
    def expect_submit_enabled(self):
        expect(self.submit_button).to_be_enabled()

    @allure.step("Проверка, что раздел результата закрыт")
    def expect_result_text_hidden(self):
        expect(self.result_text_button).to_be_hidden()

    @allure.step("Проверка текстового результата")
    def expect_result_text(self, name: str):
        expect(self.result_text_button).to_have_text(name.lower())

    @allure.step("Проверка текстового мульти результата")
    def expect_multi_result_text(self, names: list[str]):
        expected_text = ", ".join(item.lower() for item in names)
        expect(self.result_text_button).to_contain_text(expected_text)