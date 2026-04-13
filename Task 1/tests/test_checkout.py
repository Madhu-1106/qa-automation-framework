# ─────────────────────────────────────────────
#  tests/test_checkout.py
# ─────────────────────────────────────────────
import pytest
from config.config import Config
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


class TestCheckout:

    @pytest.fixture(autouse=True)
    def _navigate_to_checkout(self, logged_in_driver):
        """Add product → cart → checkout page before every test."""
        self.driver = logged_in_driver

        cart = CartPage(logged_in_driver)
        cart.open(Config.BASE_URL)
        cart.go_to_books()
        cart.open_product(Config.PRODUCT["name"])
        cart.add_to_cart()
        cart.open_cart()

        assert cart.is_product_in_cart(Config.PRODUCT["name"]), \
            "Pre-condition failed: product not in cart"

        cart.proceed_to_checkout()   # accepts terms + clicks checkout

        self.checkout = CheckoutPage(logged_in_driver)

    def test_full_checkout_success(self):
        """TC-09: Full checkout with valid billing details → order placed."""
        self.checkout.complete_checkout()
        assert self.checkout.is_order_successful(), \
            "Expected order-completed confirmation page"
