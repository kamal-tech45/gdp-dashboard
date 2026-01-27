
from playwright.sync_api import Page, expect, sync_playwright
import subprocess
import time

def test_placeholder_appears(page: Page):
    """
    This test verifies that the placeholder text appears in the multiselect
    widget when no countries are selected.
    """
    # 1. Arrange: Start the Streamlit app and go to the page.
    # The app will be started in the main block.
    page.goto("http://localhost:8501")

    # The app can take a moment to load, so wait for a known element.
    expect(page.get_by_text("GDP dashboard")).to_be_visible(timeout=20000)

    # Locate the multiselect container for more specific selections.
    multiselect_container = page.locator('div[data-testid="stMultiSelect"]')

    # 2. Act: Clear all default selections from the multiselect.
    # The "Clear all" button is the most reliable way to do this.
    clear_all_button = multiselect_container.locator('[aria-label="Clear all"]')

    # Before clicking, ensure there are items to clear.
    # We can check for a selected item's text, like "DEU".
    # This makes the test more robust in case the defaults change.
    if page.get_by_text("DEU").is_visible():
        clear_all_button.click()

    # 3. Assert: Verify that the placeholder text is now visible.
    expect(page.get_by_text("Select countries to compare")).to_be_visible()

    # 4. Screenshot: Capture the result for visual confirmation.
    page.screenshot(path="tests/placeholder_verification.png")

if __name__ == "__main__":
    # Start the Streamlit app as a subprocess.
    # Using python -m streamlit is more reliable than just 'streamlit'.
    with subprocess.Popen(["python", "-m", "streamlit", "run", "streamlit_app.py"]) as proc:

        # Allow the server some time to start up before running the test.
        # A fixed sleep is not ideal, but often necessary for servers.
        time.sleep(15)

        try:
            with sync_playwright() as p:
                browser = p.chromium.launch(headless=True)
                page = browser.new_page()
                try:
                    test_placeholder_appears(page)
                finally:
                    browser.close()
        finally:
            # Ensure the Streamlit process is terminated when the test is done.
            proc.terminate()
            proc.wait()
