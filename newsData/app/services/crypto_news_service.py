import requests
from app.core.logger import logger

CRYPTO_PANIC_API_KEY = "your_api_key_here"  # or load from .env

def fetch_crypto_news():
    logger.info("Fetching crypto news from CryptoPanic...")
    try:
        url = f"https://cryptopanic.com/api/v1/posts/?auth_token={CRYPTO_PANIC_API_KEY}&kind=news"
        response = requests.get(url)
        response.raise_for_status()
        data = response.json().get("results", [])
        return [
            {
                "title": item["title"],
                "url": item["url"],
                "source": "CryptoPanic"
            }
            for item in data if item.get("title") and item.get("url")
        ]
    except Exception as e:
        logger.error(f"CryptoPanic fetch failed: {str(e)}")
        return []
