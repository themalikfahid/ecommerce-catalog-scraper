# Catalog Scraper

A Python web scraper for the [webscraper.io e-commerce test site](https://webscraper.io/test-sites/e-commerce/static).
Built with `requests` and `BeautifulSoup4`, managed with `uv`.

---

## Project Purpose

This scraper navigates an e-commerce catalog site and collects structured product data:

- Discovers all categories and subcategories from the sidebar navigation
- Follows paginated listing pages within each subcategory
- Visits each product detail page to extract enriched data
- Exports clean, deduplicated results to CSV files

---

## Setup

### Requirements

- Python 3.9+
- [uv](https://docs.astral.sh/uv/) package manager

### Install uv (if not already installed)

```bash
pip install uv
```

### Clone and sync dependencies

```bash
git clone <your-repo-url>
cd catalog-scraper
uv sync
```

---

## Running the Scraper

```bash
uv run python src/main.py
```

Output CSV files are saved to the `data/` directory.

---

## Output Files

| File | Description |
|------|-------------|
| `data/products.csv` | All scraped products with title, price, description, rating, etc. |
| `data/category_summary.csv` | Summary statistics per subcategory |

---

## Branch Workflow

| Branch | Purpose |
|--------|---------|
| `main` | Stable, production-ready code |
| `dev` | Integration branch — all features and fixes merged here first |
| `feature/catalog-navigation` | Category/subcategory discovery, pagination, product link collection |
| `feature/product-details` | Product detail page scraping, data extraction, CSV export |
| `fix/url-resolution` | Fixed relative URL joining using `urllib.parse.urljoin` |
| `fix/deduplication` | Added deduplication to remove duplicate products by URL |

### Merge Order

```
main
 └── dev
      ├── feature/catalog-navigation  ──► merged into dev
      ├── feature/product-details     ──► merged into dev
      ├── fix/url-resolution          ──► merged into dev
      └── fix/deduplication           ──► merged into dev
                                              │
                                         merged into main
```

---

## Project Structure

```
catalog-scraper/
├── pyproject.toml
├── uv.lock
├── README.md
├── data/
│   ├── products.csv
│   └── category_summary.csv
├── src/
│   ├── main.py
│   └── scraper/
│       ├── __init__.py
│       ├── crawler.py
│       ├── parsers.py
│       ├── exporters.py
│       └── utils.py
└── tests/
    ├── __init__.py
    └── test_utils.py
```

---

## Assumptions

- The target site is static HTML — no JavaScript rendering required.
- Product URLs are unique identifiers for deduplication.
- Missing fields are stored as empty strings.
- Prices stored as plain floats (e.g., `11.99`).

## Limitations

- Speed limited by polite retry delays (1 second between retries).
- If the site changes its HTML structure, selectors may need updating.
- No proxy or advanced rate-limit handling.
