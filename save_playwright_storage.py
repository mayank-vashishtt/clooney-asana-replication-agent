from playwright.sync_api import sync_playwright

def main():
    p = sync_playwright().start()
    b = p.chromium.launch(headless=False)
    ctx = b.new_context()
    page = ctx.new_page()
    page.goto("https://app.asana.com/")
    input("Log in in the opened browser window and press Enter here after you are signed in...")
    ctx.storage_state(path="playwright-storage.json")
    b.close()
    p.stop()
    print("Saved storage to playwright-storage.json")

if __name__ == "__main__":
    main()