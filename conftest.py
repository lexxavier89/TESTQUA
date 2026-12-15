import pytest
import os
from selenium import webdriver
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.chrome.options import Options as ChromeOptions
from datetime import datetime
@pytest.fixture
def driver():
    edge_paths = [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"
    ]
    chrome_paths = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"
    ]
    browser = None
    for edge_path in edge_paths:
        if os.path.exists(edge_path):
            options = EdgeOptions()
            options.binary_location = edge_path
            options.add_argument("--start-maximized")
            options.add_experimental_option("excludeSwitches", ["enable-logging"])
            browser = webdriver.Edge(options=options)
            break
    if not browser:
        for chrome_path in chrome_paths:
            if os.path.exists(chrome_path):
                options = ChromeOptions()
                options.binary_location = chrome_path
                options.add_argument("--start-maximized")
                options.add_experimental_option("excludeSwitches", ["enable-logging"])
                browser = webdriver.Chrome(options=options)
                break
    if not browser:
        raise Exception("No browser found. Please install Chrome or Edge.")
    browser.implicitly_wait(10)
    yield browser
    browser.quit()
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, 'extra', [])
    if report.when == "call":
        driver = item.funcargs.get("driver")
        if driver:
            os.makedirs("screenshots", exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            screenshot_name = f"screenshots/{item.name}_{timestamp}.png"
            driver.save_screenshot(screenshot_name)
            
            if report.failed:
                os.makedirs("screenshots/failures", exist_ok=True)
                failure_screenshot = f"screenshots/failures/{item.name}_{timestamp}.png"
                driver.save_screenshot(failure_screenshot)
                from pytest_html import extras
                html = f'<div><img src="../{failure_screenshot}" alt="screenshot" style="width:300px;height:200px;" onclick="window.open(this.src)" align="right"/></div>'
                extra.append(extras.html(html))
                print(f"\nFailure screenshot saved: {failure_screenshot}")
    report.extra = extra
def pytest_configure(config):
    os.makedirs("reports", exist_ok=True)