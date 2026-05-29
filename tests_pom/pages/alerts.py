from selenium.webdriver.common.by import By
from .base_page import BasePage

class AlertsPage(BasePage):
    URL = "/javascript_alerts"
    ALERT_BUTTON = (By.XPATH, "//button[text()='Click for JS Alert']")
    CONFIRM_BUTTON = (By.XPATH, "//button[text()='Click for JS Confirm']")
    RESULT_TEXT = (By.ID, "result")

    def open(self):
        self.driver.get(self.base_url + self.URL)

    def trigger_alert(self):
        self.click(self.ALERT_BUTTON)

    def trigger_confirm(self):
        self.click(self.CONFIRM_BUTTON)

    def accept_js_alert(self):
        alert = self.driver.switch_to.alert
        alert.accept()

    def dismiss_js_alert(self):
        alert = self.driver.switch_to.alert
        alert.dismiss()

    def get_result_text(self):
        return self.find_element(self.RESULT_TEXT).text