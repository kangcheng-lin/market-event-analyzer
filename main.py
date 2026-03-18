from dotenv import load_dotenv
load_dotenv()

from src.news_fetcher import fetch_all_news
from src.analyzer import analyze_items
from src.writer import (
    generate_timestamp_filename,
    save_news_json,
    generate_analysis_filename,
    save_analysis_json,
    generate_analysis_csv_filename,
    save_analysis_csv
)
from config.settings import DEFAULT_FOCUS, DEFAULT_MODEL


def main():
    items = fetch_all_news()

    if not items:
        print("No news found.")
        return

    raw_filepath = generate_timestamp_filename()
    save_news_json(items, raw_filepath)
    print(f"Saved raw news to: {raw_filepath}")

    results = analyze_items(items, focus=DEFAULT_FOCUS, model=DEFAULT_MODEL)

    analysis_filepath = generate_analysis_filename()
    save_analysis_json(results, analysis_filepath)
    print(f"Saved analysis to: {analysis_filepath}")

    csv_filepath = generate_analysis_csv_filename()
    save_analysis_csv(results, csv_filepath)
    print(f"Saved analysis CSV to: {csv_filepath}")

    print(f"Saved {len(results)} analyzed items.")


if __name__ == "__main__":
    main()