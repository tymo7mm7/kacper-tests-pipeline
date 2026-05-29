import pytest
from playwright.sync_api import Page, expect

BASE_URL = "https://the-internet.herokuapp.com/login"
VALID_USERNAME = "tomsmith"
VALID_PASSWORD = "SuperSecretPassword!"
INVALID_USERNAME = "invalid_user"
INVALID_PASSWORD = "wrong_password!"

@pytest.fixture(autouse=True)
def before_each(page: Page):
    """Fixture, który przed każdym testem otwiera stronę logowania."""
    page.goto(BASE_URL)


def test_login_failure(page: Page):
    """Scenariusz negatywny: Dla błędnych danych pojawia się błąd."""
    page.locator("#username").fill(INVALID_USERNAME)
    page.locator("#password").fill(INVALID_PASSWORD)
    page.get_by_role("button", name="Login").click()

    error_flash = page.locator("#flash")
    expect(error_flash).to_be_visible()
    expect(error_flash).to_contain_text("Your username is invalid!")


def test_login_success_and_logout(page: Page):
    """Scenariusz pozytywny: Dla poprawnych danych pojawia się sukces.
    Po wylogowaniu wraca ekran logowania.
    """
    page.locator("#username").fill(VALID_USERNAME)
    page.locator("#password").fill(VALID_PASSWORD)
    page.get_by_role("button", name="Login").click()

    success_flash = page.locator("#flash")
    expect(success_flash).to_be_visible()
    expect(success_flash).to_contain_text("You logged into a secure area!")
    expect(page).to_have_url("https://the-internet.herokuapp.com/secure")

    page.get_by_role("link", name="Logout").click()

    expect(page).to_have_url(BASE_URL)
    
    logout_flash = page.locator("#flash")
    expect(logout_flash).to_contain_text("You logged out of the secure area!")
    expect(page.locator("#username")).to_be_visible()
    expect(page.locator("#password")).to_be_visible()