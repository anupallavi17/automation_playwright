from playwright.sync_api import Page,expect
def test_has_title(page:Page):
    page.goto("https://www.saucedemo.com/")
    page.locator("//input[@id='user-name']").fill('standard_user')
    page.locator("//input[@id='password']").fill("secret_sauce")
    page.locator("//input[@id='login-button']").click()
    
    product1 =page.locator('.inventory_item').filter(has= page.locator("#add-to-cart-sauce-labs-bike-light"))
    product1.locator("button").click()
    page.wait_for_timeout(5000)
    