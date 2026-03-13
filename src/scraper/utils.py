import re
import time

import requests

BASE_URL = "https://webscraper.io/test-sites/e-commerce/static"


def safe_get(url, retries=3, delay=1):
    """Make an HTTP GET request with basic retry logic."""
    for attempt in range(retries):
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            return response
        except requests.RequestException as e:
            print(f"  Attempt {attempt + 1} failed for {url}: {e}")
            if attempt < retries - 1:
                time.sleep(delay)
    print(f"  Giving up on {url}")
    return None


def resolve_url(base, href):
    """Resolve a URL path by combining base and href."""
    if not href:
        return href
    if href.startswith("http"):
        return href
    # Simple concatenation — may produce incorrect results for root-relative hrefs
    return base.rstrip("/") + "/" + href.lstrip("/")


def clean_text(text):
    """Strip and normalize whitespace from a text string."""
    if not text:
        return ""
    return " ".join(str(text).strip().split())


def parse_price(price_str):
    """Extract a numeric float from a price string like '$123.45'."""
    if not price_str:
        return None
    try:
        cleaned = re.sub(r"[^\d.]", "", str(price_str))
        return float(cleaned) if cleaned else None
    except ValueError:
        return None
