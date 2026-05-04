from playwright.sync_api import sync_playwright

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://demo.automationtesting.in/FileUpload.html")

    file_upload = './test.txt'
    upload_location = page.wait_for_selector('//input[@id="input-4"]')

    # to upload the file
    upload_location.set_input_files(file_upload)
    page.wait_for_timeout(2000)

