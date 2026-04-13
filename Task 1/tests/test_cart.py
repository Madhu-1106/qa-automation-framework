# ─────────────────────────────────────────────
#  tests/test_cart.py
# ─────────────────────────────────────────────
from locators.locators import CartLocators
import pytest
from config.config import Config
from pages.cart_page import CartPage


class TestCart:

    @pytest.fixture(autouse=True)
    def _add_product_to_cart(self, cart_page):
        """Add the Health Book to cart before every test in this class."""
        self.cart = cart_page
        cart_page.open(Config.BASE_URL)
        cart_page.go_to_books()
        cart_page.open_product(Config.PRODUCT["name"])
        cart_page.add_to_cart()
        cart_page.open_cart()

    def test_product_added_to_cart(self):
        """TC-07: Product appears in cart after adding."""
        assert self.cart.is_product_in_cart(Config.PRODUCT["name"]), \
            f"'{Config.PRODUCT['name']}' should be present in the cart"

    def test_apply_invalid_discount(self):
        """TC-08: Invalid coupon code shows exact error message from site."""
        # Exact text from screenshot Image 2 & 3
        EXPECTED_ERROR = "The coupon code you entered couldn't be applied to your order"
        self.cart.apply_discount(Config.DISCOUNT_INVALID)
        assert self.cart.is_discount_error_displayed(), \
            "Expected discount error message to be visible"
        assert EXPECTED_ERROR in self.cart.get_discount_error(), \
            f"Error text did not match. Got: '{self.cart.get_discount_error()}'"

    def test_checkout_without_accepting_terms(self):
        """TC-10: Checkout without ticking terms should not proceed."""
        self.cart.click_checkout()       # Skip accept_terms()
        # Should remain on cart page (URL still contains 'cart')
        assert "cart" in self.cart.current_url.lower() or \
               not self.cart.wait_for_url_contains("onepagecheckout"), \
            "Should not proceed to checkout without accepting terms"

