from bs4 import BeautifulSoup

from .utils import BASE_URL, clean_text, resolve_url, safe_get


def get_categories(base_url=BASE_URL):
    """
    Scrape the main page sidebar to discover all categories and subcategories.
    Returns a list of dicts: {category, subcategory, url}.
    """
    response = safe_get(base_url)
    if not response:
        print("Could not load main page.")
        return []

    soup = BeautifulSoup(response.text, "html.parser")
    categories = []

    # The sidebar navigation is rendered as <ul class="nav">
    nav = soup.find("ul", class_="nav")
    if not nav:
        print("Navigation not found on main page.")
        return []

    for cat_li in nav.find_all("li", recursive=False):
        cat_link = cat_li.find("a", recursive=False)
        if not cat_link:
            continue

        cat_name = clean_text(cat_link.get_text())
        cat_url = resolve_url(base_url, cat_link.get("href", ""))

        # Subcategories are in a nested <ul> inside the category <li>
        sub_ul = cat_li.find("ul")
        if sub_ul:
            for sub_li in sub_ul.find_all("li"):
                sub_link = sub_li.find("a")
                if sub_link:
                    sub_name = clean_text(sub_link.get_text())
                    sub_url = resolve_url(base_url, sub_link.get("href", ""))
                    categories.append(
                        {
                            "category": cat_name,
                            "subcategory": sub_name,
                            "url": sub_url,
                        }
                    )
        else:
            # No subcategories — treat the category page itself as one entry
            categories.append(
                {
                    "category": cat_name,
                    "subcategory": cat_name,
                    "url": cat_url,
                }
            )

    return categories


def get_product_links(soup, page_url):
    """Extract all product page links from a listing page."""
    links = []
    for a_tag in soup.find_all("a", class_="title"):
        href = a_tag.get("href", "")
        if href:
            links.append(resolve_url(page_url, href))
    return links


def get_next_page_url(soup, current_url):
    """Return the URL of the next pagination page, or None if there isn't one."""
    next_li = soup.find("li", class_="next")
    if next_li:
        next_a = next_li.find("a")
        if next_a and next_a.get("href"):
            return resolve_url(current_url, next_a.get("href"))
    return None


def crawl_subcategory(cat_info):
    """
    Crawl all paginated listing pages for a subcategory.
    Returns a list of dicts: {url, category, subcategory, page}.
    """
    url = cat_info["url"]
    page_num = 1
    all_product_refs = []

    print(f"  Crawling: {cat_info['category']} > {cat_info['subcategory']}")

    while url:
        response = safe_get(url)
        if not response:
            break

        soup = BeautifulSoup(response.text, "html.parser")
        links = get_product_links(soup, url)
        print(f"    Page {page_num}: found {len(links)} products")

        for link in links:
            all_product_refs.append(
                {
                    "url": link,
                    "category": cat_info["category"],
                    "subcategory": cat_info["subcategory"],
                    "page": page_num,
                }
            )

        next_url = get_next_page_url(soup, url)
        url = next_url
        page_num += 1

    return all_product_refs
