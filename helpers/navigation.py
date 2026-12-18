from playwright.sync_api import Page, expect

def click_on_single_ui_elements(page: Page):
    page.get_by_text('Single UI Elements').click()

def open_inputs_page(page: Page):
    click_on_single_ui_elements(page)
    page.get_by_role("link", name="Inputs").click()
    expect(page.get_by_role("heading", name="Input field")).to_be_visible()

def open_email_field(page: Page):
    open_inputs_page(page)
    page.get_by_role("link", name="Email field").click()
    expect(page.get_by_label("Email")).to_be_visible()

def open_password_field(page: Page):
    open_inputs_page(page)
    page.get_by_role("link", name="Password field").click()
    expect(page.get_by_label("Password")).to_be_visible()