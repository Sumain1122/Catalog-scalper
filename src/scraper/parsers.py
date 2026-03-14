from bs4 import BeautifulSoup
from .utils import clean_text, normalize_price, resolve_url

BASE_URL = "https://webscraper.io"


def parse_listing_page(html, category, subcategory, page_number):
    soup = BeautifulSoup(html, "html.parser")

    products = []

    cards = soup.select(".thumbnail")

    for card in cards:

        title_tag = card.select_one(".title")
        price_tag = card.select_one(".price")
        image_tag = card.select_one("img")

        title = clean_text(title_tag.text) if title_tag else ""
        price = normalize_price(price_tag.text) if price_tag else None

        product_url = resolve_url(BASE_URL, title_tag["href"]) if title_tag else ""
        image_url = resolve_url(BASE_URL, image_tag["src"]) if image_tag else ""

        review_count = 0
        review_tag = card.select_one(".ratings p.pull-right")
        if review_tag:
            review_count = int(review_tag.text.split()[0])

        products.append({
            "category": category,
            "subcategory": subcategory,
            "title": title,
            "price": price,
            "product_url": product_url,
            "image_url": image_url,
            "review_count": review_count,
            "description": "",
            "spec": "",
            "page_number": page_number
        })

    return products


def parse_product_detail(html):
    soup = BeautifulSoup(html, "html.parser")

    desc_tag = soup.select_one(".description")

    description = clean_text(desc_tag.text) if desc_tag else ""

    spec_tag = soup.select_one(".table")

    spec_text = clean_text(spec_tag.text) if spec_tag else ""

    return {
        "description": description,
        "spec": spec_text
    }