# ─────────────────────────────────────────────
#  locators/locators.py  –  All page locators
# ─────────────────────────────────────────────
from selenium.webdriver.common.by import By


class LoginLocators:
    EMAIL_INPUT      = (By.ID,          "Email")
    PASSWORD_INPUT   = (By.ID,          "Password")
    LOGIN_BUTTON     = (By.CSS_SELECTOR, "input.login-button")
    ERROR_MESSAGE    = (By.CSS_SELECTOR, "div.validation-summary-errors")
    LOGOUT_LINK      = (By.LINK_TEXT,    "Log out")
    REGISTER_LINK    = (By.LINK_TEXT,    "Register")


class RegisterLocators:
    GENDER_MALE      = (By.ID,          "gender-male")
    GENDER_FEMALE    = (By.ID,          "gender-female")
    FIRST_NAME       = (By.ID,          "FirstName")
    LAST_NAME        = (By.ID,          "LastName")
    EMAIL_INPUT      = (By.ID,          "Email")
    PASSWORD_INPUT   = (By.ID,          "Password")
    CONFIRM_PASSWORD = (By.ID,          "ConfirmPassword")
    REGISTER_BUTTON  = (By.ID,          "register-button")
    SUCCESS_MESSAGE  = (By.CSS_SELECTOR, "div.result")
    # Actual site renders errors as span.field-validation-error after each input
    ERROR_FIRST_NAME = (By.CSS_SELECTOR, "#FirstName ~ span.field-validation-error")
    ERROR_LAST_NAME  = (By.CSS_SELECTOR, "#LastName ~ span.field-validation-error")
    ERROR_EMAIL      = (By.CSS_SELECTOR, "#Email ~ span.field-validation-error")
    ERROR_PASSWORD   = (By.CSS_SELECTOR, "#Password ~ span.field-validation-error")


class NavLocators:
    SEARCH_INPUT     = (By.ID,          "small-searchterms")
    SEARCH_BUTTON    = (By.CSS_SELECTOR, "input.search-box-button")
    SHOPPING_CART    = (By.LINK_TEXT,    "Shopping cart")
    BOOKS_LINK       = (By.LINK_TEXT,    "Books")
    LOGO             = (By.CSS_SELECTOR, "div.header-logo a")


class SearchLocators:
    # Site renders: <div class="search-results"><div class="no-result">No products...
    NO_RESULTS_MSG   = (By.CSS_SELECTOR, "div.no-result, div.search-results > p, div.search-results .warning")
    PRODUCT_TITLES   = (By.CSS_SELECTOR, "h2.product-title a")
    SEARCH_RESULTS   = (By.CSS_SELECTOR, "div.search-results")


class CartLocators:
    DISCOUNT_INPUT   = (By.NAME,        "discountcouponcode")
    DISCOUNT_BUTTON  = (By.NAME,        "applydiscountcouponcode")
    DISCOUNT_ERROR   = (By.CSS_SELECTOR, "div.coupon-box div.message")
    DISCOUNT_SUCCESS = (By.CSS_SELECTOR, "div.coupon-box span.message-success")
    TERMS_CHECKBOX   = (By.ID,          "termsofservice")
    CHECKOUT_BUTTON  = (By.ID,          "checkout")
    PRODUCT_NAME_ROW = (By.CSS_SELECTOR, "td.product a")
    CART_TABLE       = (By.CSS_SELECTOR, "table.cart")
    EMPTY_CART_MSG   = (By.CSS_SELECTOR, "div.order-summary-content p")


class CheckoutLocators:
    # Billing
    BILLING_ADDR_SELECT  = (By.ID,          "billing-address-select")
    COUNTRY_DROPDOWN     = (By.ID,          "BillingNewAddress_CountryId")
    CITY_INPUT           = (By.ID,          "BillingNewAddress_City")
    ADDRESS_INPUT        = (By.ID,          "BillingNewAddress_Address1")
    ZIP_INPUT            = (By.ID,          "BillingNewAddress_ZipPostalCode")
    PHONE_INPUT          = (By.ID,          "BillingNewAddress_PhoneNumber")
    BILLING_NEXT         = (By.CSS_SELECTOR, "input.new-address-next-step-button")

    # Shipping
    PICKUP_IN_STORE      = (By.ID,          "PickUpInStore")
    SHIPPING_NEXT        = (By.CSS_SELECTOR,
                            'input.button-1.new-address-next-step-button[onclick="Shipping.save()"]')

    # Payment steps
    PAYMENT_METHOD_NEXT  = (By.CSS_SELECTOR, "input.payment-method-next-step-button")
    PAYMENT_INFO_NEXT    = (By.CSS_SELECTOR, "input.payment-info-next-step-button")
    CONFIRM_ORDER        = (By.CSS_SELECTOR, "input.confirm-order-next-step-button")
    SUCCESS_MESSAGE      = (By.CSS_SELECTOR, "div.section.order-completed")
    ORDER_NUMBER     = (By.CSS_SELECTOR, "div.order-number")
    TERMS_CHECKOUT       = (By.ID,          "termsofservice")
    CHECKOUT_BTN         = (By.ID,          "checkout")


class ProductLocators:
    ADD_TO_CART_BUTTON   = (By.CSS_SELECTOR, "input[id^='add-to-cart-button']")
    SUCCESS_NOTIFICATION = (By.CSS_SELECTOR, "div.bar-notification.success p")
    PRODUCT_TITLE        = (By.CSS_SELECTOR, "div.product-name h1")
