from playwright.sync_api import Page,expect
def test_has_title(page: Page):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.get_by_placeholder("Username").fill('Admin')
    page.get_by_placeholder("Password").fill('admin123')
    page.get_by_role("button",name="login").click()
    page.get_by_alt_text("Profile picture").click()
    page.wait_for_timeout(5000)
    page.get_by_text("Logout").click()

                     