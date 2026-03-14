import requests
from urllib.parse import urljoin
import time


HEADERS = {
    "User-Agent": "Mozilla/5.0"
}


def safe_request(url):
    """
    Safely request a webpage and return HTML.
    Handles errors so scraper doesn't crash.
    """
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        time.sleep(1)   # polite crawling delay
        return response.text
    except requests.RequestException as e:
        print(f"Failed to load {url} | {e}")
        return None


def resolve_url(base, link):
    """
    Convert relative links to absolute URLs.
    """
    return urljoin(base, link)


def clean_text(text):
    """
    Remove unnecessary whitespace.
    """
    if not text:
        return ""
    return " ".join(text.split()).strip()


def normalize_price(price_text):
    """
    Convert '$123.45' → 123.45
    """
    if not price_text:
        return None

    price_text = price_text.replace("$", "").strip()

    try:
        return float(price_text)
    except ValueError:
        return None


def deduplicate_products(products):
    """
    Remove duplicate products based on URL.
    """
    seen = set()
    unique = []

    for product in products:
        url = product.get("product_url")

        if url not in seen:
            seen.add(url)
            unique.append(product)

    duplicates_removed = len(products) - len(unique)

    return unique, duplicates_removed