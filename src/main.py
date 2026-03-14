from scraper.crawler import crawl_site
from scraper.exporters import export_products, export_category_summary
from scraper.utils import deduplicate_products


def main():

    print("Starting scraper...")

    products = crawl_site()

    print(f"Products scraped: {len(products)}")

    products, duplicates_removed = deduplicate_products(products)

    export_products(products)

    export_category_summary(products, duplicates_removed)

    print("Scraping completed.")


if __name__ == "__main__":
    main()