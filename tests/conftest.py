from playwright.sync_api import Page,expect
import pytest

@pytest.fixture(autouse=True)
def open_web_site_qa(page: Page):
    page.goto("https://www.qa-practice.com/")
