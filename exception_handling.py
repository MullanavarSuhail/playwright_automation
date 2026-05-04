from playwright.sync_api import sync_playwright

with sync_playwright() as playwright:
    try:

        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        page.goto("https://demo.automationtesting.in/Selectable.html")

        # store the multiple elements using list
        # elements = page.query_selector_all('b')
        # page.query_selector_all("kadnsijhdinkn")
        elements = page.query_selector_all('a')
        print(len(elements))
        for i in elements:
            # print(i.text_content())
            print(i.get_attribute('href'))
        page.wait_for_timeout(3000)

    except Exception as e:
        print(str(e))

    finally:
        print("Done")