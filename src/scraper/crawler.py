from bs4 import BeautifulSoup
from .utils import safe_request, resolve_url
from .parsers import parse_listing_page, parse_product_detail

BASE_URL = "https://webscraper.io"
START_URL = "https://webscraper.io/test-sites/e-commerce/static"


def discover_subcategories():
    """
    Discover all subcategory links from sidebar
    """
    html = safe_request(START_URL)
    soup = BeautifulSoup(html, "html.parser")

    subcategories = []

    # Only get the inner links (actual product listing pages)
    links = soup.select(".sidebar-nav li ul li a")

    for link in links:
        name = link.text.strip()
        url = resolve_url(BASE_URL, link["href"])

        subcategories.append((name, url))

    return subcategories


def crawl_subcategory(subcategory_name, subcategory_url):
    """
    Crawl all pages of a single subcategory
    """

    print(f"Crawling subcategory: {subcategory_name}")

    products = []
    page_number = 1
    next_page = subcategory_url

    while next_page:

        html = safe_request(next_page)

        if not html:
            break

        page_products = parse_listing_page(
            html,
            subcategory_name,
            subcategory_name,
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

        # Follow pagination
        next_button = soup.select_one(".pagination .next a")

        if next_button:
            next_page = resolve_url(BASE_URL, next_button["href"])
            page_number += 1
        else:
            next_page = None

    return products


def crawl_site():
    """
    Crawl entire website
    """

    all_products = []

    subcategories = discover_subcategories()

    for subcategory_name, subcategory_url in subcategories:

        sub_products = crawl_subcategory(subcategory_name, subcategory_url)

        all_products.extend(sub_products)

    return all_products