import os
from datetime import datetime
def capture_screenshot(driver, test_name):
    os.makedirs("screenshots", exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    screenshot_path = f"screenshots/{test_name}_{timestamp}.png"
    driver.save_screenshot(screenshot_path)
    return screenshot_path
def wait_for_page_load(driver, timeout=10):
    from selenium.webdriver.support.ui import WebDriverWait
    WebDriverWait(driver, timeout).until(
        lambda d: d.execute_script("return document.readyState") == "complete"
    )
def get_test_timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
def parse_price(price_string):
    return float(price_string.replace("$", "").strip())
def calculate_total(prices):
    return sum(parse_price(price) for price in prices)