# ─────────────────────────────────────────────
#  pages/checkout_page.py
# ─────────────────────────────────────────────
from pages.base_page import BasePage
from locators.locators import CheckoutLocators
from config.config import Config


class CheckoutPage(BasePage):

    # ── Billing ──────────────────────────────────────────────────────────────

    def select_new_billing_address(self):
        self.select_by_value(CheckoutLocators.BILLING_ADDR_SELECT, "")
        return self

    def fill_billing_address(self, billing=None):
        billing = billing or Config.BILLING
        self.select_by_value(CheckoutLocators.COUNTRY_DROPDOWN, billing["country_id"])
        self.type(CheckoutLocators.CITY_INPUT,    billing["city"])
        self.type(CheckoutLocators.ADDRESS_INPUT, billing["address1"])
        self.type(CheckoutLocators.ZIP_INPUT,     billing["zip"])
        self.type(CheckoutLocators.PHONE_INPUT,   billing["phone"])
        return self

    def click_billing_next(self):
        self.click(CheckoutLocators.BILLING_NEXT)
        return self

    # ── Shipping ─────────────────────────────────────────────────────────────

    def select_pickup_in_store(self):
        self.click(CheckoutLocators.PICKUP_IN_STORE)
        return self

    def click_shipping_next(self):
        self.click(CheckoutLocators.SHIPPING_NEXT)
        return self

    # ── Payment ──────────────────────────────────────────────────────────────

    def click_payment_method_next(self):
        self.click(CheckoutLocators.PAYMENT_METHOD_NEXT)
        return self

    def click_payment_info_next(self):
        self.click(CheckoutLocators.PAYMENT_INFO_NEXT)
        return self

    def confirm_order(self):
        self.click(CheckoutLocators.CONFIRM_ORDER)
        return self

    # ── Full checkout flow ───────────────────────────────────────────────────

    def complete_checkout(self, billing=None):
        """Execute every checkout step from billing → confirm."""
        self.select_new_billing_address()
        self.fill_billing_address(billing)
        self.click_billing_next()
        self.select_pickup_in_store()
        self.click_shipping_next()
        self.click_payment_method_next()
        self.click_payment_info_next()
        self.confirm_order()
        return self

    # ── Assertions ───────────────────────────────────────────────────────────

    def is_order_successful(self):
        return self.is_visible(CheckoutLocators.SUCCESS_MESSAGE)

    def get_order_number(self):
        try:
            text = self.get_text(CheckoutLocators.ORDER_NUMBER)
            # Text might be "Order number: 2270734" — extract just the number
            import re
            match = re.search(r'\d+', text)
            return match.group() if match else text.strip()
        except Exception:
            return None
