# Price Tracker

A small Python script that scrapes a product page and logs its price to a
CSV file, one row per run — so running it daily builds a price history.

Built as a demo of the kind of scraper/automation script I build to order
on Fiverr.

## What it does

1. Fetches a product page (default: a book on books.toscrape.com, a site
   made for scraping practice).
2. Extracts the product **title** and **price**.
3. Appends one row to `prices.csv` with a timestamp.

## Setup

```bash
pip install -r requirements.txt
```

## Usage

```bash
# track the default product
python price_tracker.py

# track any product page
python price_tracker.py https://example.com/some/product
```

Example `prices.csv` after a few runs:

```
timestamp,title,price
2026-12-11T14:22:01,A Light in the Attic,£51.77
2026-12-12T09:00:12,A Light in the Attic,£51.77
2026-12-13T09:00:05,A Light in the Attic,£45.29
```

## Adapting it

To track a different site, change `scrape_product()` — the two things to
find are the element holding the title (here `<h1>`) and the one holding
the price (here `<p class="price_color">`). Everything else stays the
same.

## Requirements

- Python 3.10+
- requests, beautifulsoup4 (see `requirements.txt`)
