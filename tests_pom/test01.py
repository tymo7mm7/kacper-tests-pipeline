import pytest
from selenium import webdriver
from .pages.add_remove import AddRemoveElementsPage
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

def test_add_remove_elements_feature(driver):
    page = AddRemoveElementsPage(driver)
    page.open()
    
    page.click_add_element()
    page.click_add_element()
    assert page.get_delete_buttons_count() == 2
    
    page.click_delete_element(0)
    assert page.get_delete_buttons_count() == 1