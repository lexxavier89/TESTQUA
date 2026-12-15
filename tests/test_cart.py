import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from config.config import USERNAME, PASSWORD
@pytest.fixture
def cart_with_items(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(USERNAME, PASSWORD)
    inventory_page = InventoryPage(driver)
    inventory_page.add_product_to_cart_by_name("Sauce Labs Backpack")
    inventory_page.add_product_to_cart_by_name("Sauce Labs Bike Light")
    inventory_page.click_shopping_cart()
    return driver
@pytest.mark.cart
class TestCart:
    def test_TC_CART_001_open_shopping_cart(self, cart_with_items):
        cart_page = CartPage(cart_with_items)
        assert cart_page.is_cart_page_loaded(), "Cart page not loaded"
    def test_TC_CART_002_verify_selected_product(self, cart_with_items):
        cart_page = CartPage(cart_with_items)
        product_names = cart_page.get_cart_item_names()
        assert "Sauce Labs Backpack" in product_names, "Expected product not in cart"
    def test_TC_CART_003_verify_product_price(self, cart_with_items):
        cart_page = CartPage(cart_with_items)
        prices = cart_page.get_cart_item_prices()
        assert len(prices) > 0, "No prices found in cart"
        assert all("$" in price for price in prices), "Invalid price format"
    def test_TC_CART_004_remove_product_from_cart(self, cart_with_items):
        cart_page = CartPage(cart_with_items)
        initial_count = cart_page.get_cart_items_count()
        cart_page.remove_item_by_name("Sauce Labs Backpack")
        final_count = cart_page.get_cart_items_count()
        assert final_count == initial_count - 1, "Product not removed from cart"
    def test_TC_CART_005_remove_all_products(self, cart_with_items):
        cart_page = CartPage(cart_with_items)
        cart_page.remove_item_by_name("Sauce Labs Backpack")
        cart_page.remove_item_by_name("Sauce Labs Bike Light")
        assert cart_page.is_cart_empty(), "Cart is not empty after removing all items"
    def test_TC_CART_006_continue_shopping(self, cart_with_items):
        cart_page = CartPage(cart_with_items)
        cart_page.click_continue_shopping()
        inventory_page = InventoryPage(cart_with_items)
        assert inventory_page.is_inventory_page_loaded(), "Not returned to inventory page"
    def test_TC_CART_007_proceed_to_checkout(self, cart_with_items):
        cart_page = CartPage(cart_with_items)
        cart_page.click_checkout()
        assert "checkout-step-one" in cart_with_items.current_url, "Not navigated to checkout"