# ─────────────────────────────────────────────
#  pages/login_page.py
# ─────────────────────────────────────────────
from pages.base_page import BasePage
from locators.locators import LoginLocators
from config.config import Config


class LoginPage(BasePage):

    def open(self):
        super().open(Config.LOGIN_URL)
        return self

    def enter_email(self, email):
        self.type(LoginLocators.EMAIL_INPUT, email)
        return self

    def enter_password(self, password):
        self.type(LoginLocators.PASSWORD_INPUT, password)
        return self

    def click_login(self):
        self.click(LoginLocators.LOGIN_BUTTON)
        return self

    def login(self, email, password):
        """Full login action."""
        self.enter_email(email)
        self.enter_password(password)
        self.click_login()
        return self

    def login_as_valid_user(self):
        return self.login(Config.VALID_EMAIL, Config.VALID_PASSWORD)

    # ── Assertions / state ───────────────────────────────────────────────────

    def is_logged_in(self):
        return self.is_visible(LoginLocators.LOGOUT_LINK)

    def get_error_message(self):
        return self.get_text(LoginLocators.ERROR_MESSAGE)

    def is_error_displayed(self):
        return self.is_visible(LoginLocators.ERROR_MESSAGE)
