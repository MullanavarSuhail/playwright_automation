from playwright.sync_api import sync_playwright

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    # Video directory
    context = browser.new_context(record_video_dir='./videos')
    page = context.new_page()

    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    # page.wait_for_timeout(3000)
    username = page.wait_for_selector('input[name="username"]')
    username.type("Admin")
    # page.wait_for_timeout(3000)

    password = page.wait_for_selector('input[name="password"]')
    password.type('admin123')
    #screenshot and path
    page.screenshot(path="./screenshots/login.png")
    button = page.wait_for_selector('//button[@type="submit"]')
    button.click()
    page.wait_for_timeout(2000)
    page.screenshot(path="./screenshots/homepage.png")
    page.wait_for_timeout(5000)
    context.close()