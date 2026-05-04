from playwright.sync_api import sync_playwright

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.redbus.in/")

    # Gives all the cookies
    my_cookies = page.context.cookies()
    print(my_cookies)

    page.wait_for_timeout(2000)

    # clear all the cookies
    page.context.clear_cookies()

    # insert new cookies
    new_cookies = {
        'name' : 'Suhail',
        'udid' : '1009'
    }

    # to pass the new cookies
    # page.context.add_cookies([new_cookies])

    # taking screenshot
    page.screenshot(path="screenshot.png")
    page.screenshot(path="screenshot1.png", full_page=True)
