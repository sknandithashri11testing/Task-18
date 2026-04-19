Task 18:


Base Page:
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find(self, locator):
        try:
            return self.wait.until(EC.visibility_of_element_located(locator))
        except TimeoutException:
            raise NoSuchElementException(f"Element not found: {locator}")

    def click(self, locator):
        self.find(locator).click()

    def type(self, locator, text):
        self.find(locator).clear()
        self.find(locator).send_keys(text)


Login Page:
from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):

    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    SUBMIT = (By.ID, "loginBtn")
    ERROR_MSG = (By.ID, "error")

    def open(self, url):
        self.driver.get(url)

    def login(self, username, password):
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.click(self.SUBMIT)

    def is_username_enabled(self):
        return self.find(self.USERNAME).is_enabled()

    def is_password_enabled(self):
        return self.find(self.PASSWORD).is_enabled()

    def is_submit_enabled(self):
        return self.find(self.SUBMIT).is_enabled()

    def get_error_message(self):
        return self.find(self.ERROR_MSG).text



Home Page:
from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class HomePage(BasePage):

    LOGOUT_BTN = (By.ID, "logout")

    def


Login Steps:
from behave import given, when, then
from pages.login_page import LoginPage

ZEN_URL = "https://your-zen-portal-url"

@given("user is on Zen login page")
def step_open_login(context):
    context.login = LoginPage(context.driver)
    context.login.open(ZEN_URL)

@when("user logs in with valid credentials")
def step_valid_login(context):
    context.login.login("valid_user", "valid_password")

@then("login should be successful")
def step_login_success(context):
    assert "dashboard" in context.driver.current_url

@when("user logs in with invalid credentials")
def step_invalid_login(context):
    context.login.login("invalid", "invalid")

@then("error message should be displayed")
def step_error(context):
    assert context.login.get_error_message() != ""

@then("username and password fields should be enabled")
def step_validate_inputs(context):
    assert context.login.is_username_enabled()
    assert context.login.is_password_enabled()

@then("submit button should be enabled")
def step_validate_button(context):
    assert context.login.is_submit_enabled()


Logout Defentions:

from behave import given, when, then
from pages.login_page import LoginPage
from pages.home_page import HomePage

@given("user is logged in")
def step_logged_in(context):
    context.login = LoginPage(context.driver)
    context.login.open("https://your-zen-portal-url")
    context.login.login("valid_user", "valid_password")

@when("user clicks logout")
def step_logout(context):
    context.home = HomePage(context.driver)
    context.home.logout()

@then("user should be redirected to login page")
def step_validate_logout(context):
    assert "login" in context.driver.current_url