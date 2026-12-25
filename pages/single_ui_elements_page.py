from playwright.sync_api import Page
import allure


class SingleUiElements:
    def __init__(self, page: Page):
        self.page = page

  # --- Локаторы ---
    @property
    def single_ui_elements(self):
        return self.page.get_by_text("Single UI Elements")

    # --- ДЕЙСТВИЯ ---
    @allure.step("Открыть дерево Single UI Elements")
    def open_tree_menu_page(self):
        self.single_ui_elements.click()

    @allure.step("Открыть раздел «{name}» в меню Single UI Elements")
    def open_section_single_ui_elements(self, name: str):
        self.single_ui_elements.click()
        self.page.locator("#sidebar").get_by_role("link", name=name, exact=True).click()

    def open_inputs_on_single_ui_elements(self):
        self.open_section_single_ui_elements("Inputs") # тут клик идет, но в основной функции

    def open_buttons_on_single_ui_elements(self):
        self.open_section_single_ui_elements("Buttons")


    def open_select_on_single_ui_elements(self):
        self.open_section_single_ui_elements("Select")

    def open_new_tab_on_single_ui_elements(self):
        self.open_section_single_ui_elements("New tab")

    def open_alerts_on_single_ui_elements(self):
        self.open_section_single_ui_elements("Alerts")

    def open_drag_and_drop_on_single_ui_elements(self):
        self.open_section_single_ui_elements("Drag and Drop")

    def open_iframes_on_single_ui_elements(self):
        self.open_section_single_ui_elements("Iframes")

    def open_pop_up_on_single_ui_elements(self):
        self.open_section_single_ui_elements("Pop-Up")









