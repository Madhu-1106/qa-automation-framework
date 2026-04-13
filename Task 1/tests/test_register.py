# ─────────────────────────────────────────────
#  tests/test_register.py
# ─────────────────────────────────────────────
import pytest

# Exact error strings from screenshots
ERR_FIRST_NAME = "First name is required."   # Image 6: "* First name is required."
ERR_LAST_NAME  = "Last name is required."    # Image 7: "* Last name is required."
ERR_EMAIL      = "Wrong email"               # Image 8: "* Wrong email"


class TestRegister:

    def test_successful_registration(self, register_page):
        """TC-R01: All valid fields → registration succeeds."""
        register_page.register()
        assert register_page.is_registration_successful(), \
            "Expected success message after valid registration"
        assert "Your registration completed" in register_page.get_success_message()

    def test_empty_first_name(self, register_page):
        """TC-R02: Missing first name → 'First name is required.' shown."""
        register_page.register(first="")
        error = register_page.get_field_error("first_name")
        assert error is not None, "First name error element not found"
        assert ERR_FIRST_NAME in error, \
            f"Expected '{ERR_FIRST_NAME}' but got '{error}'"

    def test_empty_last_name(self, register_page):
        """TC-R03: Missing last name → 'Last name is required.' shown."""
        register_page.register(last="")
        error = register_page.get_field_error("last_name")
        assert error is not None, "Last name error element not found"
        assert ERR_LAST_NAME in error, \
            f"Expected '{ERR_LAST_NAME}' but got '{error}'"

    def test_invalid_email_format(self, register_page):
        """TC-R04: Invalid email format → 'Wrong email' shown."""
        register_page.register(email="asaf.com")   # same format as screenshot
        error = register_page.get_field_error("email")
        assert error is not None, "Email error element not found"
        assert ERR_EMAIL in error, \
            f"Expected '{ERR_EMAIL}' but got '{error}'"

    def test_password_mismatch(self, register_page):
        """TC-R05: Confirm password doesn't match → not registered."""
        register_page.select_gender()
        register_page.enter_first_name("Test")
        register_page.enter_last_name("User")
        register_page.enter_email()
        register_page.enter_password("Password1")
        register_page.enter_confirm_password("Password2")
        register_page.click_register()
        assert not register_page.is_registration_successful(), \
            "Registration should fail when passwords don't match"

    def test_already_registered_email(self, register_page):
        """TC-R06: Already-registered email → not registered."""
        from config.config import Config
        register_page.register(email=Config.VALID_EMAIL)
        assert not register_page.is_registration_successful(), \
            "Already-registered email should be rejected"
