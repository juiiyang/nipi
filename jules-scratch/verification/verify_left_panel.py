from playwright.sync_api import sync_playwright, Page, expect

def run(playwright):
    browser = playwright.chromium.launch(headless=True)
    context = browser.new_context()
    page = context.new_page()

    # Navigate to the app
    page.goto("http://localhost:5173/")

    # Wait for the left panel to be visible
    expect(page.locator("text=Folders")).to_be_visible()
    expect(page.locator("text=Inbox")).to_be_visible()
    expect(page.locator("text=My Folders")).to_be_visible()
    expect(page.locator("text=John Doe")).to_be_visible()

    # Take a screenshot
    page.screenshot(path="jules-scratch/verification/verification.png")

    browser.close()

with sync_playwright() as playwright:
    run(playwright)
