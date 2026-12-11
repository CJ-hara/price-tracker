"""Price Tracker — scrape a product page and log its price to CSV.

Each run appends one row: timestamp, product title, current price.
Run it daily (Task Scheduler / cron) to build a price history.

Default target is books.toscrape.com, a site built for practising
scraping. Pass any product URL as an argument to track it instead:

    python price_tracker.py
    python price_tracker.py https://example.com/some/product
"""

import csv
import datetime
import sys
from pathlib import Path

import requests
from bs4 import BeautifulSoup

CSV_PATH = Path("prices.csv")
DEFAULT_URL = "http://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"
TIMEOUT = 15  # seconds


def scrape_product(url: str) -> dict:
    """Fetch a product page and return its title and price."""
    response = requests.get(url, timeout=TIMEOUT)
    response.raise_for_status()  # fail loudly on 4xx/5xx instead of saving bad data

    # response.content (bytes, not .text) lets BeautifulSoup detect the page
    # encoding itself — avoids the £-becomes-Â£ mojibake on pages with no charset
    soup = BeautifulSoup(response.content, "html.parser")

    title_tag = soup.find("h1")
    price_tag = soup.find("p", class_="price_color")
    if not title_tag or not price_tag:
        raise ValueError(f"Could not find title/price on {url} — is it a product page?")

    return {
        "title": title_tag.get_text(strip=True),
        "price": price_tag.get_text(strip=True),
    }


def append_to_csv(row: dict, csv_path: Path = CSV_PATH) -> None:
    """Append one scrape result to the CSV, creating the file with headers first."""
    is_new = not csv_path.exists()
    with csv_path.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["timestamp", "title", "price"])
        if is_new:
            writer.writeheader()
        writer.writerow(row)


def main() -> None:
    url = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_URL

    print(f"Scraping: {url}")
    product = scrape_product(url)

    row = {
        "timestamp": datetime.datetime.now().isoformat(timespec="seconds"),
        "title": product["title"],
        "price": product["price"],
    }
    append_to_csv(row)

    print(f"Logged: {row['title']} — {row['price']}  (saved to {CSV_PATH})")


if __name__ == "__main__":
    main()
