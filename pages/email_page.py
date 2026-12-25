from playwright.sync_api import Page, expect
from pytest_playwright.pytest_playwright import page
import allure
from playwright.sync_api import expect

class EmailPage:
    def __init__(self, page: Page):
        self.page = page

    # --- Локаторы ---

    @property
    def email_field_locator(self):
        return self.page.get_by_role("link", name="Email field")

    @property
    def email_title_locator(self):
        return self.page.locator("#div_id_email")

    @property
    def locator_email_field(self):
        return self.page.get_by_label("Email")

    @property
    def result_text_locator(self):
        return self.page.locator("#result-text")

    @property
    def invalid_feedback_locator(self):
        return self.page.locator("#div_id_email .invalid-feedback")


    # --- Действие ---

    @allure.step("Открыть раздел Почта")
    def open_email_field(self):
        self.email_field_locator.click()
        expect(self.email_field_locator).to_be_visible()

    @allure.step("Проверка имени оглавления страницы Почта")
    def check_email_title(self, name):
        expect(self.email_title_locator).to_contain_text(name)

    @allure.step("Проверка текста заголовка «{name}»")
    def fill_email_field(self, name):
        self.locator_email_field.fill(name)

    @allure.step("Нажать клавишу Enter")
    def submit_by_enter(self):
        self.page.keyboard.press("Enter")

    @allure.step("Проверить, что в поле email значение «{name}»")
    def check_result_text_email(self, name):
        expect(self.result_text_locator).to_be_visible()
        expect(self.result_text_locator).to_have_text(name)

    @allure.step("Проверить ошибку валидации: «{name}»")
    def check_invalid_feedback(self, name):
        expect(self.invalid_feedback_locator).to_be_visible()
        expect(self.invalid_feedback_locator).to_have_text(name)

    @allure.step("Проверка значения в поле email")
    def check_email_fild_value(self, name):
        expect(self.locator_email_field).to_be_visible()
        expect(self.locator_email_field).to_have_value(name)

    @allure.step("Проверить, что результат скрыт")
    def check_result_hidden(self):
        expect(self.result_text_locator).to_be_hidden()


