from playwright.sync_api import sync_playwright

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    # username = page.wait_for_selector('//input[@name="username"]')
    # username.type('Admin')
    #
    # password = page.wait_for_selector('//input[@name="password"]')
    # password.type('admin123')

    # button = page.wait_for_selector('//button[@type="submit"]')
    # button.click()
    # page.wait_for_timeout(5000)

    # text - //tagname[text()=""]
    forgotUP = page.wait_for_selector('//p[text()="Forgot your password? "]')
    forgotUP.click()
    page.wait_for_timeout(3000)
    browser.close()