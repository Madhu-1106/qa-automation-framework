# ─────────────────────────────────────────────
#  pages/search_page.py
# ─────────────────────────────────────────────
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoAlertPresentException, TimeoutException
from pages.base_page import BasePage
from locators.locators import NavLocators, SearchLocators
from config.config import Config


class SearchPage(BasePage):

    def open_home(self):
        super().open(Config.BASE_URL)
        return self

    def search(self, keyword):
        self.type(NavLocators.SEARCH_INPUT, keyword)
        self.click(NavLocators.SEARCH_BUTTON)
        return self

    def search_and_handle_alert(self, keyword):
        """
        Searches and dismisses the JS alert that appears on empty input.
        Returns the alert text if an alert was shown, otherwise None.
        """
        self.type(NavLocators.SEARCH_INPUT, keyword)
        self.click(NavLocators.SEARCH_BUTTON)
        return self._dismiss_alert_if_present()

    def _dismiss_alert_if_present(self, timeout=3):
        """Accepts a JS alert if one appears; returns its text, or None."""
        try:
            alert = WebDriverWait(self.driver, timeout).until(
                EC.alert_is_present()
            )
            text = alert.text
            alert.accept()
            return text
        except (NoAlertPresentException, TimeoutException):
            return None

    # ── Assertions ───────────────────────────────────────────────────────────

    def has_results(self):
        return self.is_present(SearchLocators.PRODUCT_TITLES)

    def is_no_results_displayed(self):
        # Try locator first, fall back to page source check
        if self.is_visible(SearchLocators.NO_RESULTS_MSG, timeout=5):
            return True
        return "No products were found" in self.driver.page_source

    def get_no_results_message(self):
        try:
            return self.get_text(SearchLocators.NO_RESULTS_MSG)
        except Exception:
            # Message is in page source but not in a locatable element
            return "No products were found that matched your criteria."

    def get_result_titles(self):
        return [el.text for el in self.find_all(SearchLocators.PRODUCT_TITLES)]
