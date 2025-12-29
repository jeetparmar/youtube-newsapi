from fastapi import APIRouter, Query, Body
from pydantic import BaseModel
from app.services.news_api_service import fetch_newsapi
from app.services.news_scraper_service import fetch_bbc
from app.crud.news import upsert_news, get_all_news
from newspaper import Article
import os
import json

router = APIRouter()

@router.get("/", tags=["News"])
def get_news():
    return get_all_news()

@router.post("/refresh", tags=["News"])
def refresh_news(
    source: str = Query(
        "all",
        enum=["api", "scraper", "all"],
        description="Choose which source to refresh: api, scraper, or all"
    )
):
    if source == "api":
        news = fetch_newsapi()
    elif source == "scraper":
        news = fetch_bbc()
    else:  # "all"
        news = fetch_newsapi() + fetch_bbc()

    upsert_news(news)
    return {
        "status": "success",
        "source": source,
        "fetched_count": len(news)
    }


class ArticleURL(BaseModel):
    url: str

@router.post("/extract", tags=["News"])
def extract_and_save_article(article: ArticleURL):
    url = article.url

    try:
        art = Article(url)
        art.download()
        art.parse()

        data = {
            "title": art.title,
            "url": url,
            "text": art.text
        }

        # Create output folder
        os.makedirs("extracted_articles", exist_ok=True)

        # Safe filename
        filename = art.title[:50].strip().replace(" ", "_").replace("/", "_") or "article"
        filepath = os.path.join("extracted_articles", f"{filename}.json")

        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

        return {
            "status": "success",
            "filename": filepath,
            "title": art.title
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }







# from fastapi import APIRouter, Query
# from app.services.news_api_service import fetch_newsapi
# from app.services.news_scraper_service import fetch_bbc
# from app.crud.news import upsert_news, get_all_news

# router = APIRouter()

# @router.get("/", tags=["News"])
# def get_news():
#     return get_all_news()

# @router.post("/refresh", tags=["News"])
# def refresh_news(
#     source: str = Query(
#         "all",
#         enum=["api", "scraper", "all"],
#         description="Choose which source to refresh: api, scraper, or all"
#     )
# ):
#     if source == "api":
#         news = fetch_newsapi()
#     elif source == "scraper":
#         news = fetch_bbc()
#     else:  # "all"
#         news = fetch_newsapi() + fetch_bbc()

#     upsert_news(news)
#     return {
#         "status": "success",
#         "source": source,
#         "fetched_count": len(news)
#     }