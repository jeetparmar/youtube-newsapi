import requests
from app.core.config import NEWSAPI_KEY
from app.core.logger import logger

def fetch_newsapi():
    logger.info("Fetching from NewsAPI...")
    try:
        url = (
            "https://newsapi.org/v2/everything?"
            "q=politics OR finance OR economy OR geopolitics&"
            "sortBy=publishedAt&language=en&pageSize=20&apiKey=" + NEWSAPI_KEY
        )
        response = requests.get(url)
        data = response.json()
        articles = data.get("articles", [])
        return [
        {
            "title": a["title"],
            "url": a["url"],
            "source": a["source"]["name"]
        }
        for a in articles if a.get("title") and a.get("url")
    ]
    except Exception as e:
        logger.error(f"NewsAPI fetch failed: {str(e)}")
        return []
