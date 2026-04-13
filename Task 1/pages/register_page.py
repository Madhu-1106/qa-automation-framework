# ─────────────────────────────────────────────
#  pages/register_page.py
# ─────────────────────────────────────────────
import uuid
from pages.base_page import BasePage
from locators.locators import RegisterLocators
from config.config import Config


class RegisterPage(BasePage):

    def open(self):
        super().open(Config.REGISTER_URL)
        return self

    def select_gender(self, gender="male"):
        locator = (RegisterLocators.GENDER_MALE
                   if gender == "male" else RegisterLocators.GENDER_FEMALE)
        self.click(locator)
        return self

    def enter_first_name(self, name):
        self.type(RegisterLocators.FIRST_NAME, name)
        return self

    def enter_last_name(self, name):
        self.type(RegisterLocators.LAST_NAME, name)
        return self

    def enter_email(self, email=None):
        # Generate unique e-mail by default to avoid "already registered" errors
        email = email or f"testuser_{uuid.uuid4().hex[:8]}@test.com"
        self.type(RegisterLocators.EMAIL_INPUT, email)
        return self

    def enter_password(self, password):
        self.type(RegisterLocators.PASSWORD_INPUT, password)
        return self

    def enter_confirm_password(self, password):
        self.type(RegisterLocators.CONFIRM_PASSWORD, password)
        return self

    def click_register(self):
        self.click(RegisterLocators.REGISTER_BUTTON)
        return self

    def register(self, first="Test", last="User", email=None, password="Test@1234"):
        """Full registration flow."""
        self.select_gender()
        self.enter_first_name(first)
        self.enter_last_name(last)
        self.enter_email(email)
        self.enter_password(password)
        self.enter_confirm_password(password)
        self.click_register()
        return self

    # ── Assertions ───────────────────────────────────────────────────────────

    def is_registration_successful(self):
        return self.is_visible(RegisterLocators.SUCCESS_MESSAGE)

    def get_success_message(self):
        return self.get_text(RegisterLocators.SUCCESS_MESSAGE)

    def get_field_error(self, field):
        mapping = {
            "first_name": RegisterLocators.ERROR_FIRST_NAME,
            "last_name":  RegisterLocators.ERROR_LAST_NAME,
            "email":      RegisterLocators.ERROR_EMAIL,
            "password":   RegisterLocators.ERROR_PASSWORD,
        }
        locator = mapping.get(field)
        if not locator:
            return None
        try:
            # Use presence (not visibility) — error spans exist in DOM but may be hidden
            from selenium.webdriver.support.ui import WebDriverWait
            from selenium.webdriver.support import expected_conditions as EC
            el = WebDriverWait(self.driver, 5).until(
                EC.presence_of_element_located(locator)
            )
            return el.text or el.get_attribute("data-valmsg-for") or ""
        except Exception:
            return None
