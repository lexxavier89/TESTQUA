import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from config.config import USERNAME, PASSWORD
@pytest.fixture
def logged_in_driver(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(USERNAME, PASSWORD)
    return driver
@pytest.mark.inventory
class TestInventory:
    def test_TC_PROD_001_inventory_page_loading(self, logged_in_driver):
        inventory_page = InventoryPage(logged_in_driver)
        assert inventory_page.is_inventory_page_loaded(), "Inventory page not loaded"
    def test_TC_PROD_002_product_count(self, logged_in_driver):
        inventory_page = InventoryPage(logged_in_driver)
        product_count = inventory_page.get_product_count()
        assert product_count == 6, f"Expected 6 products, found {product_count}"
    def test_TC_PROD_003_product_names_visible(self, logged_in_driver):
        inventory_page = InventoryPage(logged_in_driver)
        product_names = inventory_page.get_all_product_names()
        assert len(product_names) > 0, "No product names found"
        assert all(name != "" for name in product_names), "Some products have no name"
    def test_TC_PROD_004_product_prices_displayed(self, logged_in_driver):
        inventory_page = InventoryPage(logged_in_driver)
        product_prices = inventory_page.get_all_product_prices()
        assert len(product_prices) > 0, "No product prices found"
        assert all("$" in price for price in product_prices), "Some prices are invalid"
    def test_TC_PROD_005_add_one_product(self, logged_in_driver):
        inventory_page = InventoryPage(logged_in_driver)
        inventory_page.add_product_to_cart_by_name("Sauce Labs Backpack")
        cart_count = inventory_page.get_cart_badge_count()
        assert cart_count == "1", f"Expected cart count 1, got {cart_count}"
    def test_TC_PROD_006_add_multiple_products(self, logged_in_driver):
        inventory_page = InventoryPage(logged_in_driver)
        inventory_page.add_product_to_cart_by_name("Sauce Labs Backpack")
        inventory_page.add_product_to_cart_by_name("Sauce Labs Bike Light")
        inventory_page.add_product_to_cart_by_name("Sauce Labs Bolt T-Shirt")
        cart_count = inventory_page.get_cart_badge_count()
        assert cart_count == "3", f"Expected cart count 3, got {cart_count}"
    def test_TC_PROD_007_remove_product_from_inventory(self, logged_in_driver):
        inventory_page = InventoryPage(logged_in_driver)
        inventory_page.add_product_to_cart_by_name("Sauce Labs Backpack")
        inventory_page.add_product_to_cart_by_name("Sauce Labs Bike Light")
        inventory_page.remove_product_from_cart_by_name("Sauce Labs Backpack")
        cart_count = inventory_page.get_cart_badge_count()
        assert cart_count == "1", f"Expected cart count 1, got {cart_count}"
    def test_TC_PROD_008_sort_products_a_to_z(self, logged_in_driver):
        inventory_page = InventoryPage(logged_in_driver)
        inventory_page.sort_products("az")
        product_names = inventory_page.get_all_product_names()
        sorted_names = sorted(product_names)
        assert product_names == sorted_names, "Products not sorted A to Z"
    def test_TC_PROD_009_sort_products_z_to_a(self, logged_in_driver):
        inventory_page = InventoryPage(logged_in_driver)
        inventory_page.sort_products("za")
        product_names = inventory_page.get_all_product_names()
        sorted_names = sorted(product_names, reverse=True)
        assert product_names == sorted_names, "Products not sorted Z to A"
    def test_TC_PROD_010_sort_price_low_to_high(self, logged_in_driver):
        inventory_page = InventoryPage(logged_in_driver)
        inventory_page.sort_products("lohi")
        product_prices = inventory_page.get_all_product_prices()
        prices_float = [float(price.replace("$", "")) for price in product_prices]
        sorted_prices = sorted(prices_float)
        assert prices_float == sorted_prices, "Products not sorted by price low to high"
    def test_TC_PROD_011_sort_price_high_to_low(self, logged_in_driver):
        inventory_page = InventoryPage(logged_in_driver)
        inventory_page.sort_products("hilo")
        product_prices = inventory_page.get_all_product_prices()
        prices_float = [float(price.replace("$", "")) for price in product_prices]
        sorted_prices = sorted(prices_float, reverse=True)
        assert prices_float == sorted_prices, "Products not sorted by price high to low"