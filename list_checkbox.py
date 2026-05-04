from playwright.sync_api import sync_playwright

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://demo.automationtesting.in/Register.html")

    # List of checkboxes to select
    hobbies = ["Cricket", "Movies"]

    # Select checkboxes
    for hobby in hobbies:
        checkbox = page.query_selector(f'//input[@value="{hobby}"]')
        checkbox.check()

    # Verify all selected
    result = []
    for hobby in hobbies:
        checkbox = page.query_selector(f'//input[@value="{hobby}"]')
        result.append(checkbox.is_checked())

    if all(result):
        print("Pass")
    else:
        print("Fail")

    page.wait_for_timeout(5000)
    browser.close()