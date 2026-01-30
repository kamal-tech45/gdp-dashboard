
from playwright.sync_api import sync_playwright, expect
import time

def run(playwright):
    browser = playwright.chromium.launch()
    page = browser.new_page()

    # Go to the page and wait for it to load
    page.goto("http://localhost:8501")

    # Wait for a known element to ensure the app is ready
    expect(page.get_by_text("GDP dashboard")).to_be_visible(timeout=20000)

    # Clear default selections to reveal the placeholder
    clear_button = page.locator('[aria-label="Clear all"]')
    if clear_button.is_visible():
        clear_button.click()

    # Wait for the placeholder to be visible with an increased timeout
    placeholder = page.get_by_text("Select one or more countries")
    expect(placeholder).to_be_visible(timeout=10000)

    page.screenshot(path="ux_improvement_screenshot.png")
    browser.close()

with sync_playwright() as playwright:
    run(playwright)
