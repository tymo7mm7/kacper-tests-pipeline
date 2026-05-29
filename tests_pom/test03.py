import pytest
from selenium import webdriver
from .pages.dynamic_loading import DynamicLoadingPage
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

def test_dynamic_loading(driver):
    loading_page = DynamicLoadingPage(driver)
    loading_page.open()
    
    loading_page.click_start()
    assert loading_page.get_loaded_text() == "Hello World!"