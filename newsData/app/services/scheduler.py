from apscheduler.schedulers.background import BackgroundScheduler
from app.services.news_api_service import fetch_newsapi
from app.services.news_scraper_service import fetch_bbc
from app.crud.news import upsert_news
from app.core.logger import logger

def fetch_and_store_all_news():
    try:
        api_news = fetch_newsapi()
        scraped_news = fetch_bbc()
        combined = api_news + scraped_news
        upsert_news(combined)
        logger.info(f"Fetched and stored {len(combined)} news articles.")
    except Exception as e:
        logger.error(f"Error fetching news: {str(e)}")

def start_scheduler():
    scheduler = BackgroundScheduler()
    scheduler.add_job(fetch_and_store_all_news, 'interval', hours=1)
    scheduler.start()
