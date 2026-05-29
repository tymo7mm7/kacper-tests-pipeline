import pytest
from selenium import webdriver
from .pages.alerts import AlertsPage
from selenium.webdriver.chrome.options import Options

@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(options = options)
    yield driver
    driver.quit()

def test_js_alert_accept(driver):
    alerts_page = AlertsPage(driver)
    alerts_page.open()
    
    alerts_page.trigger_alert()
    alerts_page.accept_js_alert()
    assert alerts_page.get_result_text() == "You successfully clicked an alert"

def test_js_confirm_dismiss(driver):
    alerts_page = AlertsPage(driver)
    alerts_page.open()
    
    alerts_page.trigger_confirm()
    alerts_page.dismiss_js_alert()
    assert alerts_page.get_result_text() == "You clicked: Cancel"