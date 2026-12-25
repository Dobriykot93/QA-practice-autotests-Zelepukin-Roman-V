from playwright.sync_api import Page
from pytest_playwright.pytest_playwright import page
import allure
from playwright.sync_api import expect


class PasswordPage:
    def __init__(self, page: Page):
        self.page = page

    # --- Локаторы ---

    @property
    def locator_password_field_page(self):
        return self.page.get_by_role("link", name="Password field")

    @property
    def locator_title_password(self):
        return self.page.locator("#div_id_password")

    @property
    def locator_password_field(self):
        return self.page.get_by_label("Password")

    @property
    def invalid_feedback_locator(self):
        return self.page.locator("#div_id_password .invalid-feedback")

    @property
    def result_text_locator(self):
        return self.page.locator("#result-text")

    @property
    def text_string_locator(self):
        return self.page.get_by_label("Password")



    # --- Действие ---
    @allure.step("Открыть раздел поле пароля")
    def open_password_field(self):
        self.locator_password_field_page.click()
        expect(self.locator_password_field_page).to_be_visible()

    @allure.step("Проверка текста заголовка «{name}»")
    def check_text_title(self, name):
        expect(self.locator_title_password).to_be_visible()
        expect(self.locator_title_password).to_contain_text(name)

    @allure.step("Проверка текста заголовка «{name}»")
    def fill_password_field(self, name):
        self.locator_password_field.fill(name)

    @allure.step("Нажать клавишу Enter")
    def submit_by_enter(self):
        self.page.keyboard.press("Enter")

    @allure.step("Проверить ошибку валидации: «{name}»")
    def check_invalid_feedback(self, name):
        expect(self.invalid_feedback_locator).to_be_visible()
        expect(self.invalid_feedback_locator).to_have_text(name)

    @allure.step("Проверить, что в поле password значение «{name}»")
    def check_result_text_password(self, name):
        expect(self.result_text_locator).to_be_visible()
        expect(self.result_text_locator).to_have_text(name)

    @allure.step("Проверить, что в поле Password значение «{name}»")
    def check_text_value(self, name):
        expect(self.text_string_locator).to_be_visible()
        expect(self.text_string_locator).to_have_value(name)

    @allure.step("Проверить, что результат скрыт")
    def check_result_hidden(self):
        expect(self.result_text_locator).to_be_hidden()



