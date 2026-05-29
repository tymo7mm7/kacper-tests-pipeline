from selenium.webdriver.common.by import By
from .base_page import BasePage

class FileUploadPage(BasePage):
    URL = "/upload"
    FILE_INPUT = (By.ID, "file-upload")
    UPLOAD_BUTTON = (By.ID, "file-submit")
    UPLOADED_FILES = (By.ID, "uploaded-files")

    def open(self):
        self.driver.get(self.base_url + self.URL)

    def upload_file(self, file_path):
        self.find_element(self.FILE_INPUT).send_keys(file_path)
        self.click(self.UPLOAD_BUTTON)

    def get_uploaded_file_name(self):
        return self.find_element(self.UPLOADED_FILES).text