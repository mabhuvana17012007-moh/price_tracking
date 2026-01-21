import requests
from bs4 import BeautifulSoup
import re

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Accept-Language": "en-IN,en;q=0.9"
}

def get_product_details(url):
    response = requests.get(url, headers=HEADERS, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # Product Title
    title_tag = soup.find(id="productTitle")
    if not title_tag:
        raise Exception("Product title not found")

    product_name = title_tag.get_text(strip=True)

    # Multiple possible price locations
    price_selectors = [
        "span.a-price-whole",
        "span.a-offscreen",
        "span.apexPriceToPay span.a-offscreen"
    ]

    price_text = None

    for selector in price_selectors:
        tag = soup.select_one(selector)
        if tag:
            price_text = tag.get_text()
            break

    if not price_text:
        raise Exception("Price not found")

    # Extract numeric value
    price = int(re.sub(r"[^\d]", "", price_text))

    return product_name, price
