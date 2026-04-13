# ─────────────────────────────────────────────
#  conftest.py  –  Shared pytest fixtures
# ─────────────────────────────────────────────
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager

from config.config import Config
from pages.login_page import LoginPage
from pages.register_page import RegisterPage
from pages.search_page import SearchPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


# ── Driver factory ────────────────────────────────────────────────────────────

def _build_chrome(headless=False):
    options = webdriver.ChromeOptions()
    if headless:
        options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument(f"--window-size={Config.WINDOW_SIZE[0]},{Config.WINDOW_SIZE[1]}")
    driver = webdriver.Chrome(
        service=ChromeService(ChromeDriverManager().install()),
        options=options,
    )
    return driver


def _build_firefox(headless=False):
    options = webdriver.FirefoxOptions()
    if headless:
        options.add_argument("--headless")
    driver = webdriver.Firefox(
        service=FirefoxService(GeckoDriverManager().install()),
        options=options,
    )
    driver.set_window_size(*Config.WINDOW_SIZE)
    return driver


# ── Core driver fixture ───────────────────────────────────────────────────────

@pytest.fixture(scope="function")
def driver(request):
    """
    Provides a clean browser per test.
    Pass --browser=firefox on the CLI to switch browsers.
    Pass --headless on the CLI to run headless.
    """
    browser  = request.config.getoption("--browser",  default="chrome")
    headless = request.config.getoption("--headless", default=False)

    if browser == "firefox":
        _driver = _build_firefox(headless=bool(headless))
    else:
        _driver = _build_chrome(headless=bool(headless))

    _driver.implicitly_wait(Config.IMPLICIT_WAIT)
    _driver.set_page_load_timeout(Config.PAGE_LOAD_WAIT)
    _driver.delete_all_cookies()

    yield _driver

    _driver.quit()


# ── Authenticated driver ──────────────────────────────────────────────────────

@pytest.fixture(scope="function")
def logged_in_driver(driver):
    """Driver that's already logged in with the valid user."""
    page = LoginPage(driver)
    page.open().login_as_valid_user()
    assert page.is_logged_in(), "Pre-test login failed"
    return driver


# ── Page-object fixtures ──────────────────────────────────────────────────────

@pytest.fixture
def login_page(driver):
    page = LoginPage(driver)
    page.open()
    return page


@pytest.fixture
def register_page(driver):
    page = RegisterPage(driver)
    page.open()
    return page


@pytest.fixture
def search_page(driver):
    page = SearchPage(driver)
    page.open_home()
    return page


@pytest.fixture
def cart_page(logged_in_driver):
    """Cart page backed by an already-authenticated session."""
    return CartPage(logged_in_driver)


@pytest.fixture
def checkout_page(logged_in_driver):
    return CheckoutPage(logged_in_driver)


# ── CLI options ───────────────────────────────────────────────────────────────

def pytest_addoption(parser):
    parser.addoption("--browser",  action="store", default="chrome",
                     help="Browser to run tests on: chrome | firefox")
    parser.addoption("--headless", action="store_true", default=False,
                     help="Run browser in headless mode")
