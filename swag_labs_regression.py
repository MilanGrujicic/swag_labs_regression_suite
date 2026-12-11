'''Import playwright'''
from playwright.sync_api import Page, expect

def test_login_without_credentials(page: Page):
    '''
    As a user, I want to attempt to login without entering any credentials, 
    so that I can verify that the application displays an appropriate error message.
    '''
    page.goto("https://www.saucedemo.com/")
    expect(page).to_have_title("Swag Labs")
    page.get_by_role("button", name="Login").click()
    expected_error_message = page.locator("[data-test='error']")
    expect(expected_error_message).to_contain_text("Epic sadface: Username is required")
