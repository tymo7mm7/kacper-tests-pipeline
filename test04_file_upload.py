import os
import pytest
from playwright.sync_api import Page, expect

URL = "https://the-internet.herokuapp.com/upload"
FILE_NAME = "example.txt"


@pytest.fixture
def temp_upload_file():
    """Fixture tworzący tymczasowy plik do wgrania, 
    który jest automatycznie usuwany po zakończeniu testu.
    """
    file_path = os.path.abspath(FILE_NAME)
    with open(file_path, "w", encoding="utf-8") as f:
        f.write("Zawartosc pliku testowego Playwright")
    
    yield file_path
    
    if os.path.exists(file_path):
        os.remove(file_path)


def test_file_upload_and_validation(page: Page, temp_upload_file: str):
    """File Upload — wgrywanie pliku i walidacja nazwy na ekranie sukcesu"""
    
    page.goto(URL)
    
    file_input = page.locator("#file-upload")
    upload_button = page.locator("#file-submit")
    uploaded_files_container = page.locator("#uploaded-files")
    
    file_input.set_input_files(temp_upload_file)
    
    upload_button.click()
    
    expect(page.get_by_role("heading", name="File Uploaded!")).to_be_visible()
    
    expect(uploaded_files_container).to_be_visible()
    expect(uploaded_files_container).to_have_text(FILE_NAME)