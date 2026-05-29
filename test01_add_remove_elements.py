import pytest
from playwright.sync_api import Page, expect


def test_add_remove(page: Page):
    page.goto("https://the-internet.herokuapp.com/add_remove_elements/")

    add_button = page.locator("button", has_text="Add Element")
    delete_button = page.locator("button", has_text="Delete")

    for _ in range(3):
        add_button.click()

    expect(delete_button).to_have_count(3)
    
    delete_button.nth(0).click()

    expect(delete_button).to_have_count(2)

    for _ in range(2):
        delete_button.nth(0).click()

    expect(delete_button).to_have_count(0)