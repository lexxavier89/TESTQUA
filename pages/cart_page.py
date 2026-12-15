from selenium.webdriver.common.by import By
from pages.base_page import BasePage
class CartPage(BasePage):
    CART_CONTAINER = (By.ID, "cart_contents_container")
    CART_ITEM = (By.CLASS_NAME, "cart_item")
    CART_ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    CART_ITEM_PRICE = (By.CLASS_NAME, "inventory_item_price")
    CART_QUANTITY = (By.CLASS_NAME, "cart_quantity")
    REMOVE_BUTTON = (By.CSS_SELECTOR, "button[id^='remove']")
    CONTINUE_SHOPPING = (By.ID, "continue-shopping")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    def __init__(self, driver):
        super().__init__(driver)
    def is_cart_page_loaded(self):
        return self.is_element_visible(self.CART_CONTAINER)
    def get_cart_items_count(self):
        return len(self.find_elements(self.CART_ITEM))
    def get_cart_item_names(self):
        items = self.find_elements(self.CART_ITEM_NAME)
        return [item.text for item in items]
    def get_cart_item_prices(self):
        prices = self.find_elements(self.CART_ITEM_PRICE)
        return [price.text for price in prices]
    def remove_item_by_name(self, product_name):
        product_id = product_name.lower().replace(" ", "-")
        remove_button = (By.ID, f"remove-{product_id}")
        self.click(remove_button)
    def click_continue_shopping(self):
        self.click(self.CONTINUE_SHOPPING)
    def click_checkout(self):
        self.click(self.CHECKOUT_BUTTON)
    def is_cart_empty(self):
        return self.get_cart_items_count() == 0