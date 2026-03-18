import csv
import json
from pathlib import Path
from datetime import datetime, timezone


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
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d_%H-%M-%S")
    return f"data/raw/news_{now}.json"


def generate_analysis_filename():
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d_%H-%M-%S")
    return f"data/outputs/analysis_{now}.json"


def save_analysis_json(item, filepath):
    filepath = Path(filepath)
    filepath.parent.mkdir(parents=True, exist_ok=True)

    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(item, f, indent=4, ensure_ascii=False)


def prepare_items_for_csv(items):
    csv_ready_items = []

    for item in items:
        flattened_item = item.copy()

        for key, value in flattened_item.items():
            if isinstance(value, list):
                flattened_item[key] = " | ".join(str(v) for v in value)

        csv_ready_items.append(flattened_item)

    return csv_ready_items


def generate_analysis_csv_filename():
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d_%H-%M-%S")
    return f"data/outputs/analysis_{now}.csv"


def save_analysis_csv(items, filepath):
    filepath = Path(filepath)
    filepath.parent.mkdir(parents=True, exist_ok=True)

    csv_ready_items = prepare_items_for_csv(items)

    if not csv_ready_items:
        return

    fieldnames = csv_ready_items[0].keys()

    with open(filepath, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(csv_ready_items)