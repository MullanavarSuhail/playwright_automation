from playwright.sync_api import sync_playwright

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://demo.automationtesting.in/Register.html")

    # 1. Radio button
    radio_button = page.query_selector('//input[@value="Male"]')

    # 2.click and check
    radio_button.click()
    # radio_button.check()
    if radio_button.is_checked():
        print("Pass")
    else:
        print("Fail")

    # 3. Checkbox
    checkbox = page.query_selector('//input[@value="Cricket"]')
    checkbox.click()
    if checkbox.is_checked():
        print("Pass")
    else:
        print("Fail")
    page.wait_for_timeout(5000)
    # print("Success!")
    browser.close()