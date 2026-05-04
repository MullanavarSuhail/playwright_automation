from playwright.sync_api import sync_playwright
text_alert = []


def handle_alert(dialog):
    message = dialog.message
    text_alert.append(message)
    dialog.dismiss()


with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://demo.automationtesting.in/Alerts.html")
    # page.wait_for_timeout(5000)

    # page.wait_for_selector('//a[@href="#CancelTab"]').click()
    # page.wait_for_timeout(5000)

    # page.on("dialog", handle_alert)
    # page.wait_for_selector('//div[@id="CancelTab"]/button').click()
    # page.wait_for_timeout(5000)

    page.wait_for_selector('//a[@href="#Textbox"]').click()

    page.on("dialog", handle_alert)
    page.wait_for_selector("//div[@id='Textbox']/button").click()
    page.wait_for_timeout(4000)


    print(text_alert[0])
    browser.close()