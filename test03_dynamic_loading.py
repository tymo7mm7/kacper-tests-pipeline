import pytest
from playwright.sync_api import Page, expect

# Stałe z adresem URL i oczekiwaną treścią
URL = "https://the-internet.herokuapp.com/dynamic_loading/1"
EXPECTED_TEXT = "Hello World!"

def test_dynamic_loading_with_auto_wait(page: Page):
    """Zadanie 3: Dynamic Loading — wykorzystanie wbudowanych mechanizmów oczekiwania (waits) zamiast time.sleep()"""
    
    page.goto(URL)
    
    start_button = page.get_by_role("button", name="Start")
    finish_text_element = page.locator("#finish h4")
    
    expect(finish_text_element).not_to_be_visible()
    
    start_button.click()

    expect(finish_text_element).to_be_visible(timeout = 10000)
    expect(finish_text_element).to_have_text(EXPECTED_TEXT)