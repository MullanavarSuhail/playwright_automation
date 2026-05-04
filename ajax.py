from playwright.sync_api import sync_playwright


def handle_rejex(response):
    # ✅ only change: removed '?'
    if 'https://www.plus2net.com/php_tutorial/dd-ajax.php' in response.url:
        status = response.status
        data = response.text()
        print(f'status:{status},data:{data}')


with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://www.plus2net.com/php_tutorial/ajax_drop_down_list-demo.php")
    sel = page.wait_for_selector('//select[@id="s1"]')

    page.on("response", lambda response: handle_rejex(response))

    # ✅ only change: removed warning
    sel.select_option(value="3")

    # ✅ required to see output
    page.wait_for_timeout(3000)