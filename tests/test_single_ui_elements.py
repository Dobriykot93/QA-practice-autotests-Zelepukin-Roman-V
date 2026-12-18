import pytest
from helpers.navigation import click_on_single_ui_elements
from playwright.sync_api import Page, expect

def test_check_of_header(page: Page):
    expect(page).to_have_title("Home Page | QA Practice")

@pytest.mark.parametrize("tree_menu_element", ["Inputs", "Buttons", "Checkbox", "Select", "New tab",
        "Text area", "Alerts", "Drag and Drop", "Iframes", "Pop-Up"])

def test_open_tree_menu(page: Page, tree_menu_element):
    """открытие дерева меню"""
    click_on_single_ui_elements(page)
    expect(page.locator("#sidebar").get_by_role("link", name=tree_menu_element, exact=True)).to_be_visible()















