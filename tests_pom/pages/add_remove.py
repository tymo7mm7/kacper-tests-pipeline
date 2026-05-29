from selenium.webdriver.common.by import By
from .base_page import BasePage

class AddRemoveElementsPage(BasePage):
    URL = "/add_remove_elements/"
    ADD_BUTTON = (By.XPATH, "//button[text()='Add Element']")
    DELETE_BUTTONS = (By.CLASS_NAME, "added-manually")

    def open(self):
        self.driver.get(self.base_url + self.URL)

    def click_add_element(self):
        self.click(self.ADD_BUTTON)

    def click_delete_element(self, index=0):
        elements = self.driver.find_elements(*self.DELETE_BUTTONS)
        if elements:
            elements[index].click()

    def get_delete_buttons_count(self):
        return len(self.driver.find_elements(*self.DELETE_BUTTONS))