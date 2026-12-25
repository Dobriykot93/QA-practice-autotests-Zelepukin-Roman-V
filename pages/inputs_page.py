from playwright.sync_api import Page, expect
from pytest_playwright.pytest_playwright import page
import allure

class InputsPage:
    def __init__(self, page: Page):
        self.page = page

    # --- Локаторы ---

    @property
    def inputs_locator(self):
        return self.page.get_by_role("link", name="Text input")

    @property
    def email_field_locator(self):
        return self.page.get_by_role("link", name="Email field")

    @property
    def password_field_locator(self):
        return self.page.get_by_role("link", name="Password field")

    @property
    def text_string_locator(self):
        return self.page.get_by_label("Text string")

    @property
    def result_text_locator(self):
        return self.page.locator("#result-text")

    @property
    def invalid_feedback_locator(self):
        return self.page.locator("#div_id_text_string .invalid-feedback")

    # --- Действия ---
    @allure.step("Нажать клавишу Enter")
    def submit_by_enter(self):
        self.page.keyboard.press("Enter")

    @allure.step("Открыть раздел Поле ввода")
    def open_inputs_text(self):
        self.inputs_locator.click()
        expect(self.inputs_locator).to_be_visible()

    @allure.step("Открыть раздел Почта")
    def open_email_field(self):
        self.email_field_locator.click()
        expect(self.email_field_locator).to_be_visible()

    @allure.step("Открыть раздел поле пароля")
    def open_password_field(self):
        self.password_field_locator.click()
        expect(self.password_field_locator).to_be_visible()

    @allure.step("Ввести в поле Text string: «{name}»")
    def fill_text_string(self, name):
        self.text_string_locator.fill(name)

    @allure.step("Проверить, что в поле Text string значение «{name}»")
    def check_text_value(self, name):
        expect(self.text_string_locator).to_be_visible()
        expect(self.text_string_locator).to_have_value(name)

    @allure.step("Проверить, что в поле Text string значение «{name}»")
    def check_result_text(self, name):
        expect(self.result_text_locator).to_be_visible()
        expect(self.result_text_locator).to_have_text(name)

    @allure.step("Проверить ошибку валидации: «{name}»")
    def check_invalid_feedback(self, name):
        expect(self.invalid_feedback_locator).to_be_visible()
        expect(self.invalid_feedback_locator).to_have_text(name)

    @allure.step("Проверить, что результат скрыт")
    def check_result_hidden(self):
        expect(self.result_text_locator).to_be_hidden()




