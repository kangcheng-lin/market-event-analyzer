import feedparser
import html
from email.utils import parsedate_to_datetime
from datetime import datetime, timedelta, timezone

FEEDS = {
    "MarketWatch": "https://feeds.marketwatch.com/marketwatch/topstories",
    "Bloomberg": "https://feeds.bloomberg.com/markets/news.rss",
}


def fetch_one_feed(source_name, url):
    feed = feedparser.parse(url)
    return feed


def parse_datetime(date_str):
    if not date_str:
        return None

    dt = parsedate_to_datetime(date_str)

    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)

    return dt.astimezone(timezone.utc)


def format_datetime(dt):
    if dt is None:
        return ""

    return dt.strftime("%Y-%m-%d %H:%M:%S")


def clean_text(text):
    if not text:
        return ""

    text = html.unescape(text)
    text = " ".join(text.split())
    return text


def parse_entry(entry, source_name):
    dt = parse_datetime(getattr(entry, "published", ""))

    item = {
        "timestamp": dt,
        "date": format_datetime(dt),
        "headline": clean_text(getattr(entry, "title", "")),
        "source": source_name,
        "summary": clean_text(getattr(entry, "summary", "")),
        "link": getattr(entry, "link", "")
    }
    return item


def fetch_feed_items(source_name, url):
    feed = feedparser.parse(url)

    items = []

    for entry in feed.entries:
        item = parse_entry(entry, source_name)
        items.append(item)

    return items


def deduplicate_items(items):
    unique_items = []
    seen = set()

    for item in items:
        key = (item["date"], item["headline"], item["source"])

        if key not in seen:
            seen.add(key)
            unique_items.append(item)

    return unique_items


def filter_last_24_hours(items):
    cutoff = datetime.now(timezone.utc) - timedelta(hours=24)

    filtered_items = []

    for item in items:
        if item["timestamp"] is None:
            continue

        if item["timestamp"] >= cutoff:
            filtered_items.append(item)

    return filtered_items


def sort_items(items):
    return sorted(items, key=lambda x: x["timestamp"], reverse=True)


def fetch_all_news():
    all_items = []

    for source_name, url in FEEDS.items():
        try:
            items = fetch_feed_items(source_name, url)
            all_items.extend(items)
            print(f"Fetched {len(items)} items from {source_name}")
        except Exception as e:
            print(f"Failed to fetch {source_name}: {e}")

    all_items = deduplicate_items(all_items)
    all_items = filter_last_24_hours(all_items)
    all_items = sort_items(all_items)

    return all_items

