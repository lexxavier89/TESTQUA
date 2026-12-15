from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage
class InventoryPage(BasePage):
    INVENTORY_CONTAINER = (By.ID, "inventory_container")
    INVENTORY_ITEM = (By.CLASS_NAME, "inventory_item")
    INVENTORY_ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    INVENTORY_ITEM_PRICE = (By.CLASS_NAME, "inventory_item_price")
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, "button[id^='add-to-cart']")
    REMOVE_BUTTON = (By.CSS_SELECTOR, "button[id^='remove']")
    SHOPPING_CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    SHOPPING_CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    PRODUCT_SORT_CONTAINER = (By.CLASS_NAME, "product_sort_container")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")
    def __init__(self, driver):
        super().__init__(driver)
    def is_inventory_page_loaded(self):
        return self.is_element_visible(self.INVENTORY_CONTAINER)
    def get_product_count(self):
        return len(self.find_elements(self.INVENTORY_ITEM))
    def get_all_product_names(self):
        products = self.find_elements(self.INVENTORY_ITEM_NAME)
        return [product.text for product in products]
    def get_all_product_prices(self):
        prices = self.find_elements(self.INVENTORY_ITEM_PRICE)
        return [price.text for price in prices]
    def add_product_to_cart_by_name(self, product_name):
        product_id = product_name.lower().replace(" ", "-")
        add_button = (By.ID, f"add-to-cart-{product_id}")
        self.click(add_button)
    def remove_product_from_cart_by_name(self, product_name):
        product_id = product_name.lower().replace(" ", "-")
        remove_button = (By.ID, f"remove-{product_id}")
        self.click(remove_button)
    def get_cart_badge_count(self):
        try:
            return self.get_text(self.SHOPPING_CART_BADGE)
        except:
            return "0"
    def click_shopping_cart(self):
        self.click(self.SHOPPING_CART_LINK)
    def sort_products(self, sort_option):
        sort_dropdown = Select(self.find_element(self.PRODUCT_SORT_CONTAINER))
        sort_dropdown.select_by_value(sort_option)
    def logout(self):
        self.click(self.MENU_BUTTON)
        self.click(self.LOGOUT_LINK)