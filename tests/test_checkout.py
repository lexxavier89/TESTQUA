import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutInfoPage, CheckoutOverviewPage
from config.config import USERNAME, PASSWORD
@pytest.fixture
def checkout_page(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(USERNAME, PASSWORD)
    inventory_page = InventoryPage(driver)
    inventory_page.add_product_to_cart_by_name("Sauce Labs Backpack")
    inventory_page.click_shopping_cart()
    cart_page = CartPage(driver)
    cart_page.click_checkout()
    return driver
@pytest.mark.checkout
class TestCheckoutInfo:
    def test_TC_CHK_001_valid_information(self, checkout_page):
        checkout_info = CheckoutInfoPage(checkout_page)
        checkout_info.fill_checkout_information("John", "Doe", "12345")
        checkout_info.click_continue()
        assert "checkout-step-two" in checkout_page.current_url, "Not navigated to overview"
    def test_TC_CHK_002_empty_first_name(self, checkout_page):
        checkout_info = CheckoutInfoPage(checkout_page)
        checkout_info.fill_checkout_information("", "Doe", "12345")
        checkout_info.click_continue()
        assert checkout_info.is_error_displayed(), "Error not displayed"
        assert "First Name is required" in checkout_info.get_error_message()
    def test_TC_CHK_003_empty_last_name(self, checkout_page):
        checkout_info = CheckoutInfoPage(checkout_page)
        checkout_info.fill_checkout_information("John", "", "12345")
        checkout_info.click_continue()
        assert checkout_info.is_error_displayed(), "Error not displayed"
        assert "Last Name is required" in checkout_info.get_error_message()
    def test_TC_CHK_004_empty_postal_code(self, checkout_page):
        checkout_info = CheckoutInfoPage(checkout_page)
        checkout_info.fill_checkout_information("John", "Doe", "")
        checkout_info.click_continue()
        assert checkout_info.is_error_displayed(), "Error not displayed"
        assert "Postal Code is required" in checkout_info.get_error_message()
    def test_TC_CHK_005_all_fields_empty(self, checkout_page):
        checkout_info = CheckoutInfoPage(checkout_page)
        checkout_info.click_continue()
        assert checkout_info.is_error_displayed(), "Error not displayed"
        assert "First Name is required" in checkout_info.get_error_message()
    def test_TC_CHK_006_numeric_postal_code(self, checkout_page):
        checkout_info = CheckoutInfoPage(checkout_page)
        checkout_info.fill_checkout_information("John", "Doe", "12345")
        checkout_info.click_continue()
        assert "checkout-step-two" in checkout_page.current_url, "Valid input not accepted"
@pytest.fixture
def overview_page(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(USERNAME, PASSWORD)
    inventory_page = InventoryPage(driver)
    inventory_page.add_product_to_cart_by_name("Sauce Labs Backpack")
    inventory_page.add_product_to_cart_by_name("Sauce Labs Bike Light")
    inventory_page.click_shopping_cart()
    cart_page = CartPage(driver)
    cart_page.click_checkout()
    checkout_info = CheckoutInfoPage(driver)
    checkout_info.fill_checkout_information("John", "Doe", "12345")
    checkout_info.click_continue()
    return driver
@pytest.mark.checkout
class TestCheckoutOverview:
    def test_TC_OVR_001_verify_item_list(self, overview_page):
        overview = CheckoutOverviewPage(overview_page)
        items_count = overview.get_items_count()
        assert items_count == 2, f"Expected 2 items, found {items_count}"
    def test_TC_OVR_002_verify_item_total(self, overview_page):
        overview = CheckoutOverviewPage(overview_page)
        item_total = overview.get_item_total()
        assert item_total != "", "Item total not displayed"
        assert float(item_total) > 0, "Item total is invalid"
    def test_TC_OVR_003_verify_tax_calculation(self, overview_page):
        overview = CheckoutOverviewPage(overview_page)
        tax = overview.get_tax()
        assert tax != "", "Tax not displayed"
        assert float(tax) > 0, "Tax calculation is invalid"
    def test_TC_OVR_004_verify_final_total(self, overview_page):
        overview = CheckoutOverviewPage(overview_page)
        assert overview.verify_calculation(), "Total calculation is incorrect"
    def test_TC_OVR_005_click_cancel(self, checkout_page):
        checkout_info = CheckoutInfoPage(checkout_page)
        checkout_info.fill_checkout_information("John", "Doe", "12345")
        checkout_info.click_continue()
        overview = CheckoutOverviewPage(checkout_page)
        overview.click_cancel()
        inventory_page = InventoryPage(checkout_page)
        assert inventory_page.is_inventory_page_loaded(), "Not returned to inventory"
    def test_TC_OVR_006_click_finish(self, overview_page):
        overview = CheckoutOverviewPage(overview_page)
        overview.click_finish()
        assert "checkout-complete" in overview_page.current_url, "Order not completed"