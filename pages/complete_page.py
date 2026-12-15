from selenium.webdriver.common.by import By
from pages.base_page import BasePage
class CompletePage(BasePage):
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")
    COMPLETE_TEXT = (By.CLASS_NAME, "complete-text")
    BACK_HOME_BUTTON = (By.ID, "back-to-products")
    PONY_EXPRESS_IMAGE = (By.CLASS_NAME, "pony_express")
    def __init__(self, driver):
        super().__init__(driver)
    def is_order_complete_page_loaded(self):
        return self.is_element_visible(self.COMPLETE_HEADER)
    def get_success_header(self):
        return self.get_text(self.COMPLETE_HEADER)
    def get_success_text(self):
        return self.get_text(self.COMPLETE_TEXT)
    def click_back_home(self):
        self.click(self.BACK_HOME_BUTTON)
    def is_success_message_displayed(self):
        header = self.get_success_header()
        return "Thank you for your order" in header or "complete" in header.lower()