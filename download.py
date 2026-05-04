from playwright.sync_api import sync_playwright


def handle_download(download):
    file_location = './files/test.pdf'
    download.save_as(file_location)


with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    # context = browser.new_context()
    page = browser.new_page()

    page.goto("https://demo.automationtesting.in/FileDownload.html")

    page.on("download", handle_download)

    page.wait_for_selector('//a[@href="https://github.com//sakinala/AutomationTesting/raw/master/samplefile.pdf"]').click()
    page.wait_for_timeout(6000)