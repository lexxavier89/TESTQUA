import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutInfoPage, CheckoutOverviewPage
from pages.complete_page import CompletePage
from config.config import USERNAME, PASSWORD
@pytest.fixture
def complete_order(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(USERNAME, PASSWORD)
    inventory_page = InventoryPage(driver)
    inventory_page.add_product_to_cart_by_name("Sauce Labs Backpack")
    inventory_page.click_shopping_cart()
    cart_page = CartPage(driver)
    cart_page.click_checkout()
    checkout_info = CheckoutInfoPage(driver)
    checkout_info.fill_checkout_information("John", "Doe", "12345")
    checkout_info.click_continue()
    overview = CheckoutOverviewPage(driver)
    overview.click_finish()
    return driver
@pytest.mark.order
class TestOrder:
    def test_TC_ORD_001_complete_transaction(self, complete_order):
        complete_page = CompletePage(complete_order)
        assert complete_page.is_order_complete_page_loaded(), "Order complete page not loaded"
    def test_TC_ORD_002_verify_success_message(self, complete_order):
        complete_page = CompletePage(complete_order)
        assert complete_page.is_success_message_displayed(), "Success message not displayed"
        header = complete_page.get_success_header()
        assert header != "", "Success header is empty"
    def test_TC_ORD_003_back_to_products(self, complete_order):
        complete_page = CompletePage(complete_order)
        complete_page.click_back_home()
        inventory_page = InventoryPage(complete_order)
        assert inventory_page.is_inventory_page_loaded(), "Not returned to inventory"
    def test_TC_ORD_004_logout_functionality(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login(USERNAME, PASSWORD)
        inventory_page = InventoryPage(driver)
        inventory_page.logout()
        assert "saucedemo.com" in driver.current_url, "Not logged out"
        assert driver.current_url == "https://www.saucedemo.com/", "Not at login page"
    def test_TC_ORD_005_access_after_logout(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login(USERNAME, PASSWORD)
        inventory_page = InventoryPage(driver)
        inventory_page.logout()
        driver.get("https://www.saucedemo.com/inventory.html")
        assert "inventory.html" not in driver.current_url or login_page.is_error_displayed()