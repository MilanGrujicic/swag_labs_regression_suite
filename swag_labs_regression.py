'''Import Playwright'''
from playwright.sync_api import Page, expect, Playwright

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

def test_complete_checkout(page: Page, playwright: Playwright):
    '''
    As a user, I want to complete a purchase by adding items to the cart, 
    proceeding to checkout, and verifying that the order is successfully placed.
    '''
    playwright.selectors.set_test_id_attribute("data-test")

    # Navigate to the Swag Labs website and log in with valid credentials
    page.goto("https://www.saucedemo.com/")
    expect(page).to_have_title("Swag Labs")
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()

    # Add an item to the cart and verify that the cart count is updated
    expect(page.get_by_text("Products")).to_contain_text("Products")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    page.locator('[data-test="add-to-cart-sauce-labs-bike-light"]').click()
    cart_link = page.locator('[data-test="shopping-cart-link"]')
    expect(cart_link).to_have_attribute("aria-label", "Cart, 1 items")
    cart_link.click()

    # Proceed to checkout
    expect(page.get_by_text("Your Cart")).to_contain_text("Your Cart")
    expect(page).to_have_url("https://www.saucedemo.com/cart.html")
    page.get_by_role("button", name="Checkout").click()

    # Fill in checkout information
    expect(page.get_by_text(
        "Checkout: Your Information"
    )).to_contain_text(
        "Checkout: Your Information"
        )
    expect(page).to_have_url("https://www.saucedemo.com/checkout-step-one.html")
    page.get_by_placeholder("First Name").fill("John")
    page.get_by_placeholder("Last Name").fill("Doe")
    page.get_by_placeholder("Zip/Postal Code").fill("12345")
    page.get_by_role("button", name="Continue").click()

    # Finish checkout
    expect(page.get_by_text("Checkout: Overview")).to_contain_text("Checkout: Overview")
    expect(page).to_have_url("https://www.saucedemo.com/checkout-step-two.html")
    page.get_by_role("button", name="Finish").click()

    # Verify order completion
    expect(page.get_by_text("Checkout: Complete!")).to_contain_text("Checkout: Complete!")
    expect(page).to_have_url("https://www.saucedemo.com/checkout-complete.html")
    confirmation_message = page.locator(".complete-text")
    expect(confirmation_message).to_contain_text(
        "Your order has been dispatched, and will arrive just as fast as the pony can get there!"
    )
