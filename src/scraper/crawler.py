from bs4 import BeautifulSoup
from .utils import safe_request, resolve_url
from .parsers import parse_listing_page, parse_product_detail

BASE_URL = "https://webscraper.io"
START_URL = "https://webscraper.io/test-sites/e-commerce/static"


def discover_categories():
    """
    Discover categories and subcategories
    """
    html = safe_request(START_URL)

    soup = BeautifulSoup(html, "html.parser")

    categories = []

    category_links = soup.select(".sidebar-nav li a")

    for link in category_links:

        category_name = link.text.strip()

        category_url = resolve_url(BASE_URL, link["href"])

        categories.append((category_name, category_url))

    return categories


def crawl_category(category_name, category_url):

    print(f"Crawling category: {category_name}")

    products = []

    page_number = 1

    next_page = category_url

    while next_page:

        html = safe_request(next_page)

        if not html:
            break

        page_products = parse_listing_page(
            html,
            category_name,
            category_name,
            page_number
        )

        for product in page_products:

            detail_html = safe_request(product["product_url"])

            if detail_html:

                detail_data = parse_product_detail(detail_html)

                product["description"] = detail_data["description"]
                product["spec"] = detail_data["spec"]

        products.extend(page_products)

        soup = BeautifulSoup(html, "html.parser")

        next_button = soup.select_one(".pagination .next a")

        if next_button:
            next_page = resolve_url(BASE_URL, next_button["href"])
            page_number += 1
        else:
            next_page = None

    return products


def crawl_site():

    all_products = []

    categories = discover_categories()

    for category_name, category_url in categories:

        category_products = crawl_category(category_name, category_url)

        all_products.extend(category_products)

    return all_products
