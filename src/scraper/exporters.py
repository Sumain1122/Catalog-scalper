import csv
from collections import defaultdict


def export_products(products, output_path="data/products.csv"):
    """
    Save all product data to CSV
    """

    if not products:
        print("No products to export")
        return

    fieldnames = products[0].keys()

    with open(output_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        for product in products:
            writer.writerow(product)

    print(f"Saved product dataset to {output_path}")


def export_category_summary(products, duplicates_removed, output_path="data/category_summary.csv"):
    """
    Create summary statistics per subcategory
    """

    summary = defaultdict(list)

    for product in products:
        key = product["subcategory"]
        summary[key].append(product)

    rows = []

    for subcategory, items in summary.items():

        prices = [p["price"] for p in items if p["price"] is not None]

        avg_price = sum(prices) / len(prices) if prices else 0
        min_price = min(prices) if prices else 0
        max_price = max(prices) if prices else 0

        missing_desc = sum(1 for p in items if not p["description"])

        rows.append({
            "subcategory": subcategory,
            "total_products": len(items),
            "average_price": round(avg_price, 2),
            "min_price": min_price,
            "max_price": max_price,
            "missing_descriptions": missing_desc,
            "duplicates_removed": duplicates_removed
        })

    with open(output_path, "w", newline="", encoding="utf-8") as file:

        fieldnames = rows[0].keys()

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        for row in rows:
            writer.writerow(row)

    print(f"Saved summary report to {output_path}")