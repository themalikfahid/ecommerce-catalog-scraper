import sys
import os

# Allow imports from src/ directory
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from scraper.utils import clean_text, deduplicate, parse_price, resolve_url


# --- clean_text tests ---

def test_clean_text_strips_whitespace():
    assert clean_text("  hello   world  ") == "hello world"

def test_clean_text_empty_string():
    assert clean_text("") == ""

def test_clean_text_none():
    assert clean_text(None) == ""

def test_clean_text_tabs_and_newlines():
    assert clean_text("line1\n  line2\t") == "line1 line2"


# --- parse_price tests ---

def test_parse_price_with_dollar_sign():
    assert parse_price("$123.45") == 123.45

def test_parse_price_without_symbol():
    assert parse_price("99.99") == 99.99

def test_parse_price_empty():
    assert parse_price("") is None

def test_parse_price_none():
    assert parse_price(None) is None

def test_parse_price_integer_string():
    assert parse_price("$50") == 50.0


# --- resolve_url tests ---

def test_resolve_url_root_relative():
    base = "https://webscraper.io/test-sites/e-commerce/static"
    href = "/test-sites/e-commerce/static/computers"
    result = resolve_url(base, href)
    assert result == "https://webscraper.io/test-sites/e-commerce/static/computers"

def test_resolve_url_absolute():
    base = "https://webscraper.io/test-sites/e-commerce/static"
    href = "https://other.com/product"
    result = resolve_url(base, href)
    assert result == "https://other.com/product"

def test_resolve_url_empty_href():
    result = resolve_url("https://example.com", "")
    assert result == ""

def test_resolve_url_query_string():
    base = "https://webscraper.io/test-sites/e-commerce/static/computers/laptops"
    href = "?page=2"
    result = resolve_url(base, href)
    assert result == "https://webscraper.io/test-sites/e-commerce/static/computers/laptops?page=2"


# --- deduplicate tests ---

def test_deduplicate_removes_duplicates():
    products = [
        {"url": "https://example.com/p1", "title": "A"},
        {"url": "https://example.com/p2", "title": "B"},
        {"url": "https://example.com/p1", "title": "A duplicate"},
    ]
    unique, removed = deduplicate(products)
    assert len(unique) == 2
    assert removed == 1

def test_deduplicate_no_duplicates():
    products = [
        {"url": "https://example.com/p1"},
        {"url": "https://example.com/p2"},
    ]
    unique, removed = deduplicate(products)
    assert len(unique) == 2
    assert removed == 0

def test_deduplicate_empty_list():
    unique, removed = deduplicate([])
    assert unique == []
    assert removed == 0

def test_deduplicate_preserves_first_occurrence():
    products = [
        {"url": "https://example.com/p1", "title": "original"},
        {"url": "https://example.com/p1", "title": "duplicate"},
    ]
    unique, _ = deduplicate(products)
    assert unique[0]["title"] == "original"
