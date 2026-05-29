import pytest
from playwright.sync_api import Page, expect

URL = "https://the-internet.herokuapp.com/javascript_alerts"
PROMPT_INPUT_TEXT = "Testowy tekst od Playwright"


def test_js_alert_accept(page: Page):
    """Kryterium 1: Obsłuż JS Alert (accept)"""
    page.goto(URL)

    page.on("dialog", lambda dialog: dialog.accept())

    page.get_by_role("button", name="Click for JS Alert").click()

    result_text = page.locator("#result")
    expect(result_text).to_have_text("You successfully clicked an alert")


def test_js_confirm_dismiss(page: Page):
    """Kryterium 2: Obsłuż JS Confirm (dismiss) i zweryfikuj wynik"""
    page.goto(URL)

    def handle_confirm(dialog):
        assert dialog.type == "confirm"
        dialog.dismiss()

    page.on("dialog", handle_confirm)

    page.get_by_role("button", name="Click for JS Confirm").click()

    result_text = page.locator("#result")
    expect(result_text).to_have_text("You clicked: Cancel")


def test_js_prompt_fill_and_accept(page: Page):
    """Kryterium 3: Obsłuż JS Prompt (wpisz tekst), zaakceptuj i zweryfikuj wynik"""
    page.goto(URL)

    def handle_prompt(dialog):
        assert dialog.type == "prompt"
        dialog.accept(prompt_text=PROMPT_INPUT_TEXT)

    page.on("dialog", handle_prompt)

    page.get_by_role("button", name="Click for JS Prompt").click()

    result_text = page.locator("#result")
    expect(result_text).to_have_text(f"You entered: {PROMPT_INPUT_TEXT}")