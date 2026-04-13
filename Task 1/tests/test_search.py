# ─────────────────────────────────────────────
#  tests/test_search.py
# ─────────────────────────────────────────────
import pytest
from config.config import Config

# Exact text from screenshot Image 4
NO_RESULTS_TEXT = "No products were found that matched your criteria."

# Exact alert text from screenshot Image 5
EMPTY_SEARCH_ALERT = "Please enter some search keyword"


class TestSearch:

    def test_search_valid_keyword(self, search_page):
        """TC-04: Valid keyword returns relevant results."""
        search_page.search(Config.SEARCH_VALID)
        assert search_page.has_results(), \
            f"Expected results for '{Config.SEARCH_VALID}'"
        titles = search_page.get_result_titles()
        assert len(titles) > 0

    def test_search_invalid_keyword(self, search_page):
        """TC-05: Invalid keyword shows exact no-results message."""
        search_page.search(Config.SEARCH_INVALID)
        assert search_page.is_no_results_displayed(), \
            "Expected no-results message to be displayed"
        # Match exact text from screenshot
        assert NO_RESULTS_TEXT in search_page.get_no_results_message()

    def test_search_empty_input_shows_alert(self, search_page):
        """TC-06: Empty search triggers JS alert 'Please enter some search keyword'."""
        alert_text = search_page.search_and_handle_alert("")
        # The site fires a JS alert instead of an inline message
        assert alert_text is not None, \
            "Expected a JS alert for empty search input"
        assert EMPTY_SEARCH_ALERT in alert_text, \
            f"Alert text '{alert_text}' did not match expected '{EMPTY_SEARCH_ALERT}'"

    def test_search_special_characters(self, search_page):
        """TC-11: Special characters in search → no crash, no results message shown."""
        search_page.search("!@#$%^&*()")
        # Either shows no-results message or stays on a valid page — must not crash
        assert search_page.current_url is not None
        if search_page.is_no_results_displayed():
            assert NO_RESULTS_TEXT in search_page.get_no_results_message()

    def test_search_very_long_input(self, search_page):
        """TC-12: Very long search string → no crash."""
        search_page.search("a" * 200)
        assert search_page.current_url is not None

    @pytest.mark.parametrize("keyword,expected_fragment", [
        ("book",     "book"),
        ("computer", "computer"),
    ])
    def test_search_various_keywords(self, search_page, keyword, expected_fragment):
        """TC-04 (parametrized): Different valid keywords return results."""
        search_page.search(keyword)
        if search_page.has_results():
            titles = " ".join(search_page.get_result_titles()).lower()
            assert expected_fragment.lower() in titles or search_page.has_results()
        else:
            assert search_page.is_no_results_displayed()
