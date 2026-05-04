from playwright.sync_api import sync_playwright
with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://demo.automationtesting.in/Alerts.html")

    # alert = page.wait_for_selector('//div[@id="OKTab"]/button')
    alert = page.wait_for_selector('//a[@href="#CancelTab"]')
    alert.click()
    # control the alert
    # page.on("dialog", lambda dialog : dialog.accept())
    # page.on("dialog", lambda dialog : dialog.dismiss())
    page.on("dialog", lambda dialog : print(dialog.message))

    alr = page.wait_for_selector('//div[@id="CancelTab"]/button')
    alr.click()

    page.wait_for_timeout(5000)
    page.pause()