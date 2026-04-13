# ─────────────────────────────────────────────
#  tests/test_login.py
# ─────────────────────────────────────────────
import pytest
from config.config import Config


class TestLogin:

    def test_valid_login(self, login_page):
        """TC-01: Valid credentials → user is logged in."""
        login_page.login(Config.VALID_EMAIL, Config.VALID_PASSWORD)
        assert login_page.is_logged_in(), \
            "Expected 'Log out' to be visible after a valid login"

    def test_invalid_login(self, login_page):
        """TC-02: Wrong credentials → error message is displayed."""
        login_page.login(Config.INVALID_EMAIL, Config.INVALID_PASSWORD)
        assert login_page.is_error_displayed(), \
            "Expected error message for invalid credentials"
        assert "Login was unsuccessful" in login_page.get_error_message()

    def test_empty_email(self, login_page):
        """TC-03a: Empty email field → validation error shown."""
        login_page.enter_password("somepassword").click_login()
        assert login_page.is_error_displayed() or not login_page.is_logged_in(), \
            "Login should not succeed with empty email"

    def test_empty_password(self, login_page):
        """TC-03b: Empty password field → validation error shown."""
        login_page.enter_email(Config.VALID_EMAIL).click_login()
        assert not login_page.is_logged_in(), \
            "Login should not succeed with empty password"

    def test_empty_both_fields(self, login_page):
        """TC-03c: Both fields empty → not logged in."""
        login_page.click_login()
        assert not login_page.is_logged_in(), \
            "Login should not succeed when both fields are empty"

    def test_special_characters_in_email(self, login_page):
        """TC-11: Special characters in email → handled gracefully."""
        login_page.login("!#$%^&*()@test.com", "pass123")
        assert not login_page.is_logged_in(), \
            "Login should fail for special-character email"

    def test_very_long_credentials(self, login_page):
        """TC-12: Extremely long inputs → no crash."""
        long_str = "a" * 300
        login_page.login(long_str, long_str)
        # Should not crash; logged in state is irrelevant
        assert login_page.current_url is not None
