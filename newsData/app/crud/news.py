import json
from typing import List, Dict
from datetime import datetime
from pathlib import Path

DATA_FILE = Path("news_data.json")

def load_existing_news() -> List[Dict]:
    if DATA_FILE.exists():
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def upsert_news(news_list: List[Dict]):
    existing_news = load_existing_news()
    seen_urls = set(item["url"] for item in existing_news)

    new_items = []
    for item in news_list:
        if item["url"] not in seen_urls:
            item["published_at"] = datetime.utcnow().isoformat()
            new_items.append(item)

    updated_news = existing_news + new_items
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(updated_news, f, indent=2)

def get_all_news() -> List[Dict]:
    return load_existing_news()
