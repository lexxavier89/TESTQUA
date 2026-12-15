BASE_URL = "https://www.saucedemo.com/"
USERNAME = "standard_user"
PASSWORD = "secret_sauce"
BROWSER = "chrome"
IMPLICIT_WAIT = 10
EXPLICIT_WAIT = 10
TEST_USERS = {
    "standard_user": {"username": "standard_user", "password": "secret_sauce", "expected": "normal"},
    "locked_out_user": {"username": "locked_out_user", "password": "secret_sauce", "expected": "locked"},
    "problem_user": {"username": "problem_user", "password": "secret_sauce", "expected": "problem"},
    "performance_glitch_user": {"username": "performance_glitch_user", "password": "secret_sauce", "expected": "slow"},
    "error_user": {"username": "error_user", "password": "secret_sauce", "expected": "error"},
    "visual_user": {"username": "visual_user", "password": "secret_sauce", "expected": "visual"}
}