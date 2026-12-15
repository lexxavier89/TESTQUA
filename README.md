# SauceDemo Automation Testing

Automated testing framework for SauceDemo e-commerce application using Python, Pytest, and Selenium WebDriver with Page Object Model design pattern.

## Project Structure
```
├── config/
│   └── config.py
├── pages/
│   ├── base_page.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   ├── checkout_page.py
│   └── complete_page.py
├── tests/
│   ├── test_login.py
│   ├── test_inventory.py
│   ├── test_cart.py
│   ├── test_checkout.py
│   ├── test_order.py
│   ├── test_logout.py
│   └── test_additional.py
├── reports/
├── screenshots/
├── conftest.py
├── pytest.ini
└── requirements.txt
```

## Technologies
- Python 3.x
- Selenium WebDriver
- Pytest
- pytest-html
- pytest-xdist
- pytest-rerunfailures

## Installation

```bash
pip install -r requirements.txt
```

## Test Execution

Run all tests:
```bash
pytest
```

Generate HTML report:
```bash
pytest --html=reports/test_report.html --self-contained-html
```

Run specific test module:
```bash
pytest tests/test_login.py -v
```

Run tests by marker:
```bash
pytest -m login
```

## Test Coverage

**Total Test Cases: 57**

- Login & Authentication: 8 tests
- Product Inventory: 11 tests
- Shopping Cart: 7 tests
- Checkout Process: 12 tests
- Order & Logout: 7 tests
- Additional & Edge Cases: 12 tests

## Test Accounts

| Username | Password |
|----------|----------|
| standard_user | secret_sauce |
| locked_out_user | secret_sauce |
| problem_user | secret_sauce |
| performance_glitch_user | secret_sauce |
| error_user | secret_sauce |
| visual_user | secret_sauce |

## Configuration

Edit `config/config.py` to modify test settings:
```python
BASE_URL = "https://www.saucedemo.com/"
USERNAME = "standard_user"
PASSWORD = "secret_sauce"
```

## Features

- Page Object Model (POM) design pattern
- Explicit waits with WebDriverWait
- Automatic screenshot capture on failure
- HTML test reports
- Pytest fixtures and parametrization
- Multiple test markers for organization

## Target Application

https://www.saucedemo.com/
