import pytest
import os
from selenium import webdriver
from .pages.file_upload import FileUploadPage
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

def test_file_upload(driver):
    upload_page = FileUploadPage(driver)
    upload_page.open()
    
    temp_file = os.path.abspath("temp_test_file.txt")
    with open(temp_file, "w") as f:
        f.write("Test POM uploadu")

    try:
        upload_page.upload_file(temp_file)
        assert upload_page.get_uploaded_file_name() == "temp_test_file.txt"
    finally:
        if os.path.exists(temp_file):
            os.remove(temp_file)