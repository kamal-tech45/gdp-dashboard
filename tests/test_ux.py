
import pytest
from playwright.sync_api import Page, expect
import subprocess
import time
import os

@pytest.fixture(scope="module", autouse=True)
def run_streamlit_app():
    """
    Fixture to start and stop the Streamlit app for the test module.
    """
    # Command to run the streamlit app
    command = ["python", "-m", "streamlit", "run", "streamlit_app.py"]

    # Start the streamlit app as a subprocess
    process = subprocess.Popen(command)

    # Wait for the app to be ready.
    time.sleep(15)

    yield

    # Teardown: stop the streamlit app
    process.terminate()
    process.wait()

def test_multiselect_placeholder(page: Page):
    """
    Test that the multiselect widget shows a placeholder when cleared.
    """
    page.goto("http://localhost:8501")

    # Wait for the app to be fully loaded by waiting for the title.
    # Increased timeout to handle slow app startup.
    expect(page.get_by_text("GDP dashboard")).to_be_visible(timeout=20000)

    # Locate the multiselect widget's container.
    multiselect_container = page.locator(".stMultiSelect")

    # The multiselect has default values. We need to clear them.
    # Click the 'x' (clear all) button inside the multiselect.
    clear_button = multiselect_container.locator('[aria-label="Clear all"]')
    expect(clear_button).to_be_visible()
    clear_button.click()

    # Now that the selections are cleared, the placeholder should be visible.
    expect(page.get_by_text("Select one or more countries")).to_be_visible()

    # Take a screenshot for visual verification.
    os.makedirs("tests", exist_ok=True)
    page.screenshot(path="tests/screenshot.png")
