from selenium.webdriver.common.by import By
from .base_page import BasePage

class DynamicLoadingPage(BasePage):
    URL = "/dynamic_loading/1"
    START_BUTTON = (By.CSS_SELECTOR, "#start button")
    FINISH_TEXT = (By.ID, "finish")

    def open(self):
        self.driver.get(self.base_url + self.URL)

    def click_start(self):
        self.click(self.START_BUTTON)

    def get_loaded_text(self):
        return self.wait_for_visibility(self.FINISH_TEXT, timeout=15).text