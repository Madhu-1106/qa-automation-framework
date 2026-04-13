# ─────────────────────────────────────────────
#  pages/base_page.py  –  Shared page helpers
# ─────────────────────────────────────────────
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from config.config import Config


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait   = WebDriverWait(driver, Config.EXPLICIT_WAIT)

    # ── Element helpers ──────────────────────────────────────────────────────

    def find(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def find_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator):
        self.wait.until(EC.presence_of_all_elements_located(locator))
        return self.driver.find_elements(*locator)

    def click(self, locator):
        self.find_clickable(locator).click()

    def type(self, locator, text):
        el = self.find_visible(locator)
        el.clear()
        el.send_keys(text)

    def get_text(self, locator):
        return self.find_visible(locator).text

    def is_visible(self, locator, timeout=5):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except Exception:
            return False

    def is_present(self, locator, timeout=5):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return True
        except Exception:
            return False

    def select_by_value(self, locator, value):
        Select(self.find(locator)).select_by_value(value)

    def wait_for_url_contains(self, text):
        self.wait.until(EC.url_contains(text))

    def wait_for_text_in_element(self, locator, text):
        return self.wait.until(EC.text_to_be_present_in_element(locator, text))

    def wait_for_element_invisible(self, locator):
        self.wait.until(EC.invisibility_of_element_located(locator))

    # ── Navigation ───────────────────────────────────────────────────────────

    def open(self, url):
        self.driver.get(url)

    @property
    def page_source(self):
        return self.driver.page_source

    @property
    def current_url(self):
        return self.driver.current_url
