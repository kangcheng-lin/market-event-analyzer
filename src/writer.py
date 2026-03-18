import json
from pathlib import Path
from datetime import datetime


def prepare_items_for_json(items):
    json_ready_items = []

    for item in items:
        cleaned_item = item.copy()
        cleaned_item.pop("timestamp", None)
        json_ready_items.append(cleaned_item)

    return json_ready_items


def save_news_json(items, filepath):
    filepath = Path(filepath)
    filepath.parent.mkdir(parents=True, exist_ok=True)

    json_ready_items = prepare_items_for_json(items)

    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(json_ready_items, f, indent=4, ensure_ascii=False)


def generate_timestamp_filename():
    now = datetime.utcnow().strftime("%Y-%m-%d_%H-%M")
    return f"data/raw/news_{now}.json"