
from playwright.sync_api import Page, expect, sync_playwright

def verify_placeholder(page: Page):
    """
    This test verifies that the multiselect widget on the GDP dashboard
    correctly displays a placeholder when no countries are selected.
    """
    # 1. Arrange: Go to the Streamlit app's URL.
    page.goto("http://localhost:8501")

    # Wait for the main dashboard heading to be visible to ensure the app has loaded.
    expect(page.get_by_text("GDP dashboard")).to_be_visible(timeout=20000)

    # 2. Act: Clear the default selections from the multiselect widget.
    # The 'Clear all' button is the most reliable way to empty the selection.
    clear_all_button = page.locator('[aria-label="Clear all"]')
    if clear_all_button.is_visible():
        clear_all_button.click()

    # 3. Assert: Check if the placeholder text is now visible.
    # We expect to see "Choose countries to display" in the multiselect input area.
    placeholder = page.get_by_text("Choose countries to display")
    expect(placeholder).to_be_visible()

    # 4. Screenshot: Capture the state of the widget for visual verification.
    page.screenshot(path="e2e/placeholder_verification.png")

if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        try:
            verify_placeholder(page)
        finally:
            browser.close()
