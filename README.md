# Catalog Scraper Mini Project

## Project Overview

This project implements a **catalog web scraper** for the test e-commerce website:

https://webscraper.io/test-sites/e-commerce/static

The scraper automatically discovers the site structure, navigates through categories and listing pages, visits product detail pages, cleans and normalizes the extracted data, removes duplicates, and exports the final dataset to CSV files.

The project was implemented following strict academic constraints such as using only **Python, uv package manager, requests, and BeautifulSoup**.

---

# Target Website

The scraper extracts product information from:

https://webscraper.io/test-sites/e-commerce/static

The site contains multiple categories, paginated product listings, and product detail pages.

---

# Tools & Technologies

The project uses only the allowed tools:

* Python
* uv package manager
* requests
* beautifulsoup4
* Git / GitHub

Forbidden tools such as **Selenium, Playwright, or Scrapy** were not used.

---

# Features Implemented

The scraper implements the following required capabilities:

### 1. Multi-Page Crawling

The crawler automatically discovers categories and navigates through listing pages including pagination.

### 2. Product Detail Scraping

Each product page is opened to extract additional details such as description and specifications.

### 3. URL Resolution

Relative URLs are converted into absolute URLs to ensure correct navigation.

### 4. Data Cleaning

Extracted data is cleaned by:

* removing extra whitespace
* converting prices into numeric format
* safely handling missing fields

### 5. Deduplication

Duplicate products are removed based on their product URL.

### 6. Error Handling

The scraper handles:

* missing fields
* failed requests
* unexpected page structures

---

# Data Extracted Per Product

The scraper collects the following fields:

* category
* subcategory
* product title
* price
* product URL
* image URL
* description
* review count
* specification / important detail field
* source page number

---

# Output Files

The scraper generates two output files inside the **data/** folder.

## 1. products.csv

Contains the complete dataset of scraped products.

Example columns:

* category
* subcategory
* title
* price
* product_url
* image_url
* description
* review_count
* spec
* page_number

---

## 2. category_summary.csv

Provides aggregated statistics per subcategory.

Fields include:

* subcategory
* total_products
* average_price
* min_price
* max_price
* missing_descriptions
* duplicates_removed

---

# Project Structure

```
catalog-scraper
│
├── data
│   ├── products.csv
│   └── category_summary.csv
│
├── src
│   └── scraper
│       ├── crawler.py
│       ├── parsers.py
│       ├── exporters.py
│       └── utils.py
│
├── tests
│   ├── test_parsers.py
│   └── test_utils.py
│
├── pyproject.toml
├── README.md
└── uv.lock
```

---

# Installation & Setup

### 1. Clone the Repository

```
git clone <repository-url>
cd catalog-scraper
```

---

### 2. Install Dependencies

This project uses **uv** for dependency management.

```
uv sync
```

---

### 3. Run the Scraper

```
uv run python src/main.py
```

---

# Expected Output

After running the scraper, the following files will be generated:

```
data/products.csv
data/category_summary.csv
```

---

# Git Branching Workflow

The project follows the required Git workflow.

Branches used:

```
main
dev
feature/catalog-navigation
feature/product-details
fix/url-resolution
fix/deduplication
```

Workflow:

1. Development occurs in feature branches.
2. Feature branches are merged into `dev`.
3. Fix branches are created for bug fixes.
4. After testing, `dev` is merged into `main`.

Direct commits to `main` are avoided.

---

# Assumptions

* Product URLs are treated as unique identifiers.
* Missing descriptions are handled safely.
* Prices are normalized into floating-point values.

---

# Limitations

* The scraper runs sequentially and does not use concurrency.
* Website structure changes may require selector updates.
* The scraper only targets the provided test website.

---

# Conclusion

This project demonstrates how to build a structured and maintainable web scraping pipeline using Python with proper modular design, data cleaning, error handling, and reproducible project management using **uv and Git**.
