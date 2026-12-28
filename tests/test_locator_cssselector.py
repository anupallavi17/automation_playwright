from playwright.sync_api import Page,expect
def test_has_title(page: Page):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.locator("input[placeholder='Username']").fill('Admin')
    page.locator("input[placeholder='Password']").fill("admin123")
    page.locator("button[type='submit']").click()
    page.wait_for_timeout(5000)