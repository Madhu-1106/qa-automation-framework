# ─────────────────────────────────────────────
#  config/config.py  –  Central configuration
# ─────────────────────────────────────────────

class Config:
    BASE_URL        = "https://demowebshop.tricentis.com"
    LOGIN_URL       = f"{BASE_URL}/login"
    REGISTER_URL    = f"{BASE_URL}/register"

    # Credentials
    VALID_EMAIL     = "madhums6095@gmail.com"
    VALID_PASSWORD  = "madhums"

    INVALID_EMAIL   = "wrong@gmail.com"
    INVALID_PASSWORD = "wrong123"

    # Browser
    BROWSER         = "chrome"
    HEADLESS        = False
    WINDOW_SIZE     = (1920, 1080)

    # Waits (seconds)
    IMPLICIT_WAIT   = 0          # keep at 0 when using explicit waits
    EXPLICIT_WAIT   = 15
    PAGE_LOAD_WAIT  = 30

    # Test data
    DISCOUNT_INVALID = "TEST123"
    SEARCH_VALID     = "book"
    SEARCH_INVALID   = "xyz123"

    BILLING = {
        "country_id" : "41",       # India
        "city"        : "Bengaluru",
        "address1"    : "Nagrabhavi",
        "zip"         : "560091",
        "phone"       : "9765432893",
    }

    PRODUCT = {
        "category"   : "Books",
        "name"       : "Health Book",
        "add_to_cart_id" : "add-to-cart-button-22",
    }
