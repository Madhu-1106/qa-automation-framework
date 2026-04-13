# Saiwell QA Assignment – Test Automation Project

A complete test automation project built with **Python**, **Pytest**, **Selenium**, and **Requests**.
Covers UI automation (Task 1), manual testing (Task 2), and API testing (Task 3).

---

## 📁 Project Structure

```
demowebshop_framework/
│
├── Task 1/                          # UI Automation – Selenium + Pytest
│   ├── config/
│   │   └── config.py                # Central config: URLs, credentials, timeouts, test data
│   ├── locators/
│   │   └── locators.py              # All page locators grouped by page (By selectors)
│   ├── pages/
│   │   ├── base_page.py             # Shared helpers: click, type, explicit waits
│   │   ├── login_page.py            # Login page object
│   │   ├── register_page.py         # Registration page object
│   │   ├── search_page.py           # Search page object
│   │   ├── cart_page.py             # Cart page object
│   │   └── checkout_page.py         # Checkout page object
│   ├── tests/
│   │   ├── test_login.py            # Login test cases (valid, invalid, edge cases)
│   │   ├── test_register.py         # Registration test cases
│   │   ├── test_search.py           # Search test cases
│   │   ├── test_cart.py             # Cart test cases
│   │   └── test_checkout.py         # End-to-end checkout test
│   ├── reports/                     # Auto-generated HTML reports
│   ├── conftest.py                  # Pytest fixtures: driver setup/teardown, page objects
│   └── pytest.ini                   # Pytest configuration
│
├── Task 2/                          # Manual Testing – Test Cases & Bug Report
│   └── Task2.pdf                    # Test cases, bug report, and test summary
│
├── Task 3/                          # API Testing – Requests + Pytest
│   └── test_api.py                  # GET, POST, PUT, DELETE API tests
│
├── requirements.txt                 # Single requirements file for all tasks
└── README.md                        # This file
```

---

## ✅ Test Coverage

### Task 1 – UI Automation (https://demowebshop.tricentis.com)

| Module | Test Cases |
|---|---|
| **Login** | Valid login, invalid login, empty email, empty password, empty both fields, special characters, long credentials |
| **Register** | Successful registration, empty first name, empty last name, invalid email, password mismatch, already registered email |
| **Search** | Valid keyword, invalid keyword (no results), empty search (JS alert), special characters, long input, parametrized keywords |
| **Cart** | Add product to cart, apply invalid discount code, checkout without accepting terms |
| **Checkout** | Full end-to-end checkout, order number present on confirmation page |

**Total: 25 automated test cases**

### Task 2 – Manual Testing

Documented in `Task 2/Task2.pdf`. Covers manual test cases, expected vs actual results, and bug report.

### Task 3 – API Testing (https://jsonplaceholder.typicode.com)

| Method | Test Cases |
|---|---|
| **GET** | Get users (200 OK), get non-existent user (404) |
| **POST** | Create user with valid payload (201), create user with empty payload |
| **PUT** | Update user with valid payload (200), update user with empty payload |
| **DELETE** | Delete existing user (200), delete non-existent user |

**Total: 8 automated test cases**

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| Python 3.13 | Programming language |
| Pytest | Test framework |
| Selenium 4 | Browser automation |
| WebDriver Manager | Auto-manages ChromeDriver |
| Requests | HTTP API testing |
| pytest-html | HTML test reports |

---

## ⚙️ Design Patterns & Standards (Task 1)

- **Page Object Model (POM)** — Each page has its own class; tests never call Selenium directly
- **Base Page** — All shared Selenium helpers (click, type, waits) live in `BasePage`
- **Centralized Locators** — All `By` selectors are in `locators.py`, never hardcoded in tests
- **Explicit Waits** — `WebDriverWait` + `expected_conditions` used throughout; zero `time.sleep()`
- **Fixtures** — Driver setup/teardown, login, and all page objects managed via `conftest.py`
- **Config File** — URLs, credentials, timeouts, and test data all in one place (`config.py`)
- **No Code Repetition** — Common flows (login, add to cart) reused across tests via fixtures and page methods

---

## 🚀 Setup & Installation

### Prerequisites
- Python 3.8+
- Google Chrome browser
- Git (optional)

### Install all dependencies (single command for all tasks)

```bash
cd demowebshop_framework
pip install -r requirements.txt
```

This installs everything needed for Task 1 (selenium, webdriver-manager) and Task 3 (requests) in one shot.

---

## ▶️ Running Tests

### Run Task 1 (UI tests) only
```bash
cd "Task 1"
pytest
```

### Run Task 3 (API tests) only
```bash
cd "Task 3"
pytest test_api.py
```

### Run both tasks together from root
```bash
cd demowebshop_framework
pytest "Task 1" "Task 3"
```

### Run with HTML report
```bash
pytest --html=reports/report.html --self-contained-html
```

### Run in headless mode (no browser window)
```bash
pytest --headless
```

### Run on Firefox instead of Chrome
```bash
pytest --browser=firefox
```

### Run a specific test file
```bash
pytest "Task 1/tests/test_login.py"
```

### Run a specific test case
```bash
pytest "Task 1/tests/test_login.py::TestLogin::test_valid_login"
```

### Run both tasks sequentially with separate reports
```bash
pytest "Task 1" --html="Task 1/reports/report.html" --self-contained-html; pytest "Task 3" --html="Task 3/report.html" --self-contained-html
```

---

## 📊 Test Report

After running pytest, an HTML report is auto-generated at:
```
Task 1/reports/report.html
```
Open it in any browser to see a detailed pass/fail summary with error traces.

---

## 🔧 Configuration

All key settings for Task 1 are in `Task 1/config/config.py`:

```python
BASE_URL       = "https://demowebshop.tricentis.com"
VALID_EMAIL    = "madhums6095@gmail.com"
VALID_PASSWORD = "madhums"
EXPLICIT_WAIT  = 15        # seconds
BROWSER        = "chrome"
HEADLESS       = False
```

Change these values to update credentials, timeouts, or switch browsers without touching any test code.

---

## 📝 Test Cases Document

Detailed manual test cases including steps and expected results are documented in:
```
Task 2/Task2.pdf
```

Automated test case reference is in:
```
Task 1/tests/
```

Covers: Login, Registration, Search, Cart, Checkout, and Edge Cases (special characters, long inputs, empty fields, slow network simulation).
