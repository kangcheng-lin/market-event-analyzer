from src.news_fetcher import fetch_all_news
from src.writer import save_news_json, generate_timestamp_filename

items = fetch_all_news()

print()
print("Total number of items:", len(items))

filepath = generate_timestamp_filename()

save_news_json(items, filepath)

print(f"Saved news to {filepath}")