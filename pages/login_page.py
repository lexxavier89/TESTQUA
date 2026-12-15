from selenium.webdriver.common.by import By
from pages.base_page import BasePage
class LoginPage(BasePage):
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")
    ERROR_BUTTON = (By.CSS_SELECTOR, ".error-button")
    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://www.saucedemo.com/"
    def open(self):
        self.driver.get(self.url)
    def enter_username(self, username):
        self.enter_text(self.USERNAME, username)
    def enter_password(self, password):
        self.enter_text(self.PASSWORD, password)
    def click_login(self):
        self.click(self.LOGIN_BUTTON)
    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)
    def is_error_displayed(self):
        return self.is_element_visible(self.ERROR_MESSAGE)
    def is_logged_in(self):
        return "inventory.html" in self.get_current_url()