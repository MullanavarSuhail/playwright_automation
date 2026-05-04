from playwright.sync_api import sync_playwright
with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://demo.automationtesting.in/Selectable.html")

    # Hover
    page.wait_for_selector('//a[text()="SwitchTo"]').hover()

    # click
    page.wait_for_selector('//a[text()="SwitchTo"]').click()

    # double click
    page.wait_for_selector('//a[text()="SwitchTo"]').dblclick()

    # left click
    page.wait_for_selector('//a[text()="SwitchTo"]').click(button="left")

    # shift click
    page.wait_for_selector('//a[text()="SwitchTo"]').click(modifiers=["Shift"])

    # keyboard actions
    page.wait_for_selector('//a[text()="SwitchTo"]').press("A")
    # A-Z, a-z, 0-9, F1-F12, All special character, ArrowRight, ArrowDown, ArrowLeft, ArrowUp, Enter, Cntrl, Command
    page.wait_for_selector('//a[text()="SwitchTo"]').press("$")


    page.wait_for_timeout(3000)