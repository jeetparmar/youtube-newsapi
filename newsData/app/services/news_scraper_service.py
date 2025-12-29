from playwright.sync_api import sync_playwright
from app.core.logger import logger

def fetch_bbc():
    logger.info("Scraping BBC News with Playwright...")

    articles = []

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()
            page.goto("https://www.bbc.com/news", timeout=60000)
            page.wait_for_timeout(3000)  # Let the page load fully

            elements = page.locator("a.gs-c-promo-heading").all()

            for el in elements[:10]:
                title = el.inner_text().strip()
                href = el.get_attribute("href")
                if title and href:
                    full_url = href if href.startswith("http") else f"https://www.bbc.com{href}"
                    articles.append({
                        "title": title,
                        "url": full_url,
                        "source": "BBC"
                    })

            browser.close()

        logger.info(f"Fetched {len(articles)} articles from BBC.")
        return articles

    except Exception as e:
        logger.error(f"Error scraping BBC: {str(e)}")
        return []
