from playwright.sync_api import sync_playwright

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://demo.automationtesting.in/Register.html")
    # Select Drop
    # 1. Find the select Location
    # select_dropdown = page.query_selector('//select[@id="Skills"]')

    # 2. Select the option
    # select_dropdown.select_option(label="APIs")
    # page.wait_for_timeout(5000)
    # page.pause()

    # 3. Direct select without using 1 and 2 option
    page.select_option('//select[@id="Skills"]', label='APIs')
    page.wait_for_timeout(5000)
    print("Success!")
    browser.close()