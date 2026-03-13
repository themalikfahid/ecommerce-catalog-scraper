from scraper.crawler import crawl_subcategory, get_categories


def main():
    print("=== Catalog Scraper ===")
    print("Target: https://webscraper.io/test-sites/e-commerce/static\n")

    # Discover categories and subcategories
    print("Discovering categories and subcategories...")
    categories = get_categories()

    if not categories:
        print("No categories found. Exiting.")
        return

    print(f"\nFound {len(categories)} subcategories:")
    for c in categories:
        print(f"  {c['category']} > {c['subcategory']}")
        print(f"    URL: {c['url']}")

    # Collect all product links across all subcategories and pages
    print("\nCollecting product links (with pagination)...")
    all_product_refs = []
    for cat_info in categories:
        refs = crawl_subcategory(cat_info)
        all_product_refs.extend(refs)

    print(f"\nTotal product links collected: {len(all_product_refs)}")


if __name__ == "__main__":
    main()
