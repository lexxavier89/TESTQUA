from selenium.webdriver.common.by import By
from pages.base_page import BasePage
class CheckoutInfoPage(BasePage):
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    CANCEL_BUTTON = (By.ID, "cancel")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")
    def __init__(self, driver):
        super().__init__(driver)
    def enter_first_name(self, first_name):
        self.enter_text(self.FIRST_NAME, first_name)
    def enter_last_name(self, last_name):
        self.enter_text(self.LAST_NAME, last_name)
    def enter_postal_code(self, postal_code):
        self.enter_text(self.POSTAL_CODE, postal_code)
    def fill_checkout_information(self, first_name, last_name, postal_code):
        if first_name:
            self.enter_first_name(first_name)
        if last_name:
            self.enter_last_name(last_name)
        if postal_code:
            self.enter_postal_code(postal_code)
    def click_continue(self):
        self.click(self.CONTINUE_BUTTON)
    def click_cancel(self):
        self.click(self.CANCEL_BUTTON)
    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)
    def is_error_displayed(self):
        return self.is_element_visible(self.ERROR_MESSAGE)
class CheckoutOverviewPage(BasePage):
    CART_ITEM = (By.CLASS_NAME, "cart_item")
    ITEM_TOTAL = (By.CLASS_NAME, "summary_subtotal_label")
    TAX = (By.CLASS_NAME, "summary_tax_label")
    TOTAL = (By.CLASS_NAME, "summary_total_label")
    FINISH_BUTTON = (By.ID, "finish")
    CANCEL_BUTTON = (By.ID, "cancel")
    def __init__(self, driver):
        super().__init__(driver)
    def get_items_count(self):
        return len(self.find_elements(self.CART_ITEM))
    def get_item_total(self):
        text = self.get_text(self.ITEM_TOTAL)
        return text.replace("Item total: $", "")
    def get_tax(self):
        text = self.get_text(self.TAX)
        return text.replace("Tax: $", "")
    def get_total(self):
        text = self.get_text(self.TOTAL)
        return text.replace("Total: $", "")
    def click_finish(self):
        self.click(self.FINISH_BUTTON)
    def click_cancel(self):
        self.click(self.CANCEL_BUTTON)
    def verify_calculation(self):
        item_total = float(self.get_item_total())
        tax = float(self.get_tax())
        total = float(self.get_total())
        expected_total = round(item_total + tax, 2)
        return abs(total - expected_total) < 0.01