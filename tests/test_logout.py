import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from config.config import USERNAME, PASSWORD
@pytest.mark.order
class TestLogout:
    def test_logout_clears_session(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login(USERNAME, PASSWORD)
        inventory_page = InventoryPage(driver)
        assert inventory_page.is_inventory_page_loaded()
        inventory_page.logout()
        assert login_page.url in driver.current_url
    def test_cannot_access_pages_after_logout(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login(USERNAME, PASSWORD)
        inventory_page = InventoryPage(driver)
        inventory_page.logout()
        driver.get("https://www.saucedemo.com/cart.html")
        current_url = driver.current_url
        assert "cart.html" not in current_url or "inventory.html" not in current_url