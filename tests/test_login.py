import pytest
from pages.login_page import LoginPage
from config.config import PASSWORD
@pytest.mark.login
class TestLogin:
    def test_TC_LOGIN_001_valid_credentials(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("standard_user", PASSWORD)
        assert login_page.is_logged_in()
        assert "inventory.html" in driver.current_url
    def test_TC_LOGIN_002_invalid_username(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("invalid_user", PASSWORD)
        assert login_page.is_error_displayed()
        error_message = login_page.get_error_message()
        assert "Epic sadface" in error_message or "do not match" in error_message
    def test_TC_LOGIN_003_invalid_password(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("standard_user", "wrong_password")
        assert login_page.is_error_displayed()
        error_message = login_page.get_error_message()
        assert "Epic sadface" in error_message or "do not match" in error_message
    def test_TC_LOGIN_004_empty_username(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("", PASSWORD)
        assert login_page.is_error_displayed()
        error_message = login_page.get_error_message()
        assert "Username is required" in error_message
    def test_TC_LOGIN_005_empty_password(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("standard_user", "")
        assert login_page.is_error_displayed()
        error_message = login_page.get_error_message()
        assert "Password is required" in error_message
    def test_TC_LOGIN_006_locked_out_user(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("locked_out_user", PASSWORD)
        assert login_page.is_error_displayed()
        error_message = login_page.get_error_message()
        assert "locked out" in error_message.lower()
    def test_TC_LOGIN_007_both_fields_empty(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("", "")
        assert login_page.is_error_displayed()
        error_message = login_page.get_error_message()
        assert "Username is required" in error_message
@pytest.mark.login
@pytest.mark.parametrize("username,password,expected_result", [
    ("standard_user", "secret_sauce", "success"),
    ("invalid_user", "secret_sauce", "error"),
    ("standard_user", "wrong_password", "error"),
    ("", "", "error"),
    ("locked_out_user", "secret_sauce", "locked"),
])
def test_login_parametrized(driver, username, password, expected_result):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(username, password)
    if expected_result == "success":
        assert login_page.is_logged_in()
    elif expected_result == "locked":
        assert login_page.is_error_displayed()
        assert "locked out" in login_page.get_error_message().lower()
    else:
        assert login_page.is_error_displayed()