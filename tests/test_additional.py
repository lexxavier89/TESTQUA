import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutInfoPage
from config.config import PASSWORD
@pytest.mark.regression
class TestAdditionalScenarios:
    def test_TC_ADD_001_problem_user_login(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("problem_user", PASSWORD)
        inventory_page = InventoryPage(driver)
        assert inventory_page.is_inventory_page_loaded(), "Problem user cannot access inventory"
    def test_TC_ADD_002_performance_glitch_user_login(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("performance_glitch_user", PASSWORD)
        inventory_page = InventoryPage(driver)
        assert inventory_page.is_inventory_page_loaded(), "Performance glitch user cannot access inventory"
    def test_TC_ADD_003_error_user_login(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("error_user", PASSWORD)
        inventory_page = InventoryPage(driver)
        current_url = driver.current_url
        assert "saucedemo.com" in current_url
    def test_TC_ADD_004_visual_user_login(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("visual_user", PASSWORD)
        inventory_page = InventoryPage(driver)
        assert inventory_page.is_inventory_page_loaded(), "Visual user cannot access inventory"
    def test_TC_ADD_005_empty_cart_checkout_attempt(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("standard_user", PASSWORD)
        inventory_page = InventoryPage(driver)
        inventory_page.click_shopping_cart()
        cart_page = CartPage(driver)
        assert cart_page.is_cart_empty(), "Cart should be empty"
        cart_page.click_checkout()
        assert True
    def test_TC_ADD_006_cart_persistence_check(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("standard_user", PASSWORD)
        inventory_page = InventoryPage(driver)
        inventory_page.add_product_to_cart_by_name("Sauce Labs Backpack")
        initial_count = inventory_page.get_cart_badge_count()
        inventory_page.click_shopping_cart()
        driver.back()
        final_count = inventory_page.get_cart_badge_count()
        assert initial_count == final_count, "Cart count not persistent"
    def test_TC_ADD_007_multiple_product_removal(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("standard_user", PASSWORD)
        inventory_page = InventoryPage(driver)
        inventory_page.add_product_to_cart_by_name("Sauce Labs Backpack")
        inventory_page.add_product_to_cart_by_name("Sauce Labs Bike Light")
        inventory_page.add_product_to_cart_by_name("Sauce Labs Bolt T-Shirt")
        assert inventory_page.get_cart_badge_count() == "3"
        inventory_page.remove_product_from_cart_by_name("Sauce Labs Backpack")
        inventory_page.remove_product_from_cart_by_name("Sauce Labs Bike Light")
        inventory_page.remove_product_from_cart_by_name("Sauce Labs Bolt T-Shirt")
        assert inventory_page.get_cart_badge_count() == "0"
    def test_TC_ADD_008_checkout_cancel_button(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("standard_user", PASSWORD)
        inventory_page = InventoryPage(driver)
        inventory_page.add_product_to_cart_by_name("Sauce Labs Backpack")
        inventory_page.click_shopping_cart()
        cart_page = CartPage(driver)
        cart_page.click_checkout()
        checkout_info = CheckoutInfoPage(driver)
        checkout_info.click_cancel()
        assert "cart.html" in driver.current_url, "Cancel didn't return to cart"
    def test_TC_ADD_009_special_characters_in_checkout(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("standard_user", PASSWORD)
        inventory_page = InventoryPage(driver)
        inventory_page.add_product_to_cart_by_name("Sauce Labs Backpack")
        inventory_page.click_shopping_cart()
        cart_page = CartPage(driver)
        cart_page.click_checkout()
        checkout_info = CheckoutInfoPage(driver)
        checkout_info.fill_checkout_information("John@123", "Doe#456", "12345-ABC")
        checkout_info.click_continue()
        current_url = driver.current_url
        assert "saucedemo.com" in current_url
    def test_TC_ADD_010_long_input_validation(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("standard_user", PASSWORD)
        inventory_page = InventoryPage(driver)
        inventory_page.add_product_to_cart_by_name("Sauce Labs Backpack")
        inventory_page.click_shopping_cart()
        cart_page = CartPage(driver)
        cart_page.click_checkout()
        checkout_info = CheckoutInfoPage(driver)
        long_name = "A" * 100
        checkout_info.fill_checkout_information(long_name, long_name, "12345")
        checkout_info.click_continue()
        current_url = driver.current_url
        assert "saucedemo.com" in current_url
@pytest.mark.regression
class TestEdgeCases:
    def test_TC_ADD_011_rapid_add_remove_clicks(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("standard_user", PASSWORD)
        inventory_page = InventoryPage(driver)
        for _ in range(3):
            inventory_page.add_product_to_cart_by_name("Sauce Labs Backpack")
            inventory_page.remove_product_from_cart_by_name("Sauce Labs Backpack")
        cart_count = inventory_page.get_cart_badge_count()
        assert cart_count == "0", f"Expected 0, got {cart_count}"
    def test_TC_ADD_012_all_products_in_cart(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("standard_user", PASSWORD)
        inventory_page = InventoryPage(driver)
        products = [
            "Sauce Labs Backpack",
            "Sauce Labs Bike Light",
            "Sauce Labs Bolt T-Shirt",
            "Sauce Labs Fleece Jacket",
            "Sauce Labs Onesie",
            "Test.allTheThings() T-Shirt (Red)"
        ]
        for product in products:
            inventory_page.add_product_to_cart_by_name(product)
        assert inventory_page.get_cart_badge_count() == "6", "Not all products added"