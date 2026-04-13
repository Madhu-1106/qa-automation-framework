# ─────────────────────────────────────────────
#  pages/cart_page.py
# ─────────────────────────────────────────────
from pages.base_page import BasePage
from locators.locators import NavLocators, CartLocators, ProductLocators
from config.config import Config
from selenium.webdriver.common.by import By

class CartPage(BasePage):

    def open_cart(self):
        self.click(NavLocators.SHOPPING_CART)
        self.wait_for_url_contains("cart")
        return self

    def navigate_to_category(self, category_name):
        self.click((NavLocators.BOOKS_LINK[0], category_name))
        return self

    def go_to_books(self):
        self.click(NavLocators.BOOKS_LINK)
        return self

    def open_product(self, product_link_text):
        from selenium.webdriver.common.by import By
        self.click((By.LINK_TEXT, product_link_text))
        return self

    def add_to_cart(self):
        self.click(ProductLocators.ADD_TO_CART_BUTTON)
        # Wait for success notification
        self.wait_for_text_in_element(
            ProductLocators.SUCCESS_NOTIFICATION, "added"
        )
        return self

    def apply_discount(self, code):
        self.type(CartLocators.DISCOUNT_INPUT, code)
        self.click(CartLocators.DISCOUNT_BUTTON)
        return self

    def accept_terms(self):
        self.click(CartLocators.TERMS_CHECKBOX)
        return self

    def click_checkout(self):
        self.click(CartLocators.CHECKOUT_BUTTON)
        return self

    def proceed_to_checkout(self):
        """Accept terms then click checkout."""
        self.accept_terms()
        self.click_checkout()
        return self

    # ── Assertions ───────────────────────────────────────────────────────────

    def is_product_in_cart(self, product_name):
        rows = self.find_all(CartLocators.PRODUCT_NAME_ROW)
        return any(product_name in el.text for el in rows)

    def is_discount_error_displayed(self):
        return self.is_visible(CartLocators.DISCOUNT_ERROR)

    def get_discount_error(self):
        return self.get_text(CartLocators.DISCOUNT_ERROR)

    def is_discount_applied(self):
        return self.is_visible(CartLocators.DISCOUNT_SUCCESS)

    def is_cart_empty(self):
        msg = self.find(CartLocators.EMPTY_CART_MSG).text
        return "empty" in msg.lower()
