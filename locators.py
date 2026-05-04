from playwright.sync_api import sync_playwright

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    page = browser.new_page()

    #using Id example 1
    # page.goto("https://demo.automationtesting.in/")
    # emailtxtbox = page.wait_for_selector('#email')
    # emailtxtbox.type('test@gmail.com')
    # page.wait_for_timeout(5000)
    # button = page.wait_for_selector('#enterimg')
    # button.click()
    # page.wait_for_timeout(5000)
    # browser.close()

    #using Id example 2
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    # page.wait_for_timeout(5000)
    username = page.wait_for_selector("input[name='username']")
    username.type('Admin')
    # page.wait_for_timeout(5000)
    password = page.wait_for_selector("input[name='password']")
    password.type('admin123')

    button = page.wait_for_selector("button[type='submit']")
    button.click()
    page.wait_for_timeout(5000)
    # page.pause()
