from bs4 import BeautifulSoup

from .utils import clean_text, parse_price, resolve_url, safe_get


def parse_product_detail(product_ref):
    """
    Fetch a product detail page and extract all required fields.
    Returns a dict with product data, or None if the page fails to load.
    """
    url = product_ref["url"]
    response = safe_get(url)
    if not response:
        print(f"    Skipping (failed to load): {url}")
        return None

    soup = BeautifulSoup(response.text, "html.parser")

    # --- Title ---
    title = ""
    title_tag = soup.find("h4", class_="card-title")
    if not title_tag:
        title_tag = soup.find("a", class_="title")
    if not title_tag:
        title_tag = soup.find("h4")
    if title_tag:
        title = clean_text(title_tag.get_text())

    # --- Price ---
    price_str = ""
    price_tag = soup.find("h4", class_="price")
    if not price_tag:
        price_tag = soup.find(class_="price")
    if price_tag:
        price_str = clean_text(price_tag.get_text())
    price = parse_price(price_str)

    # --- Description ---
    description = ""
    desc_tag = soup.find("p", class_="description")
    if not desc_tag:
        desc_tag = soup.find("p", class_="card-text")
    if desc_tag:
        description = clean_text(desc_tag.get_text())

    # --- Reviews and Rating ---
    review_count = ""
    rating = ""
    ratings_div = soup.find("div", class_="ratings")
    if ratings_div:
        review_p = ratings_div.find("p", class_="pull-right")
        if review_p:
            review_count = clean_text(review_p.get_text())
        stars = ratings_div.find_all("span", class_="glyphicon-star")
        rating = str(len(stars)) if stars else ""

    # --- Image URL ---
    image_url = ""
    img_tag = soup.find("img", class_="img-responsive")
    if img_tag:
        image_url = resolve_url(url, img_tag.get("src", ""))

    # --- Extra spec (table or list on detail page) ---
    spec = ""
    spec_table = soup.find("table", class_="table")
    if spec_table:
        spec = clean_text(spec_table.get_text())

    return {
        "category": product_ref["category"],
        "subcategory": product_ref["subcategory"],
        "title": title,
        "price": price,
        "url": url,
        "image_url": image_url,
        "description": description,
        "review_count": review_count,
        "rating": rating,
        "spec": spec,
        "page": product_ref["page"],
    }
