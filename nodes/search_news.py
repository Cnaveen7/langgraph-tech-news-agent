from state import AgentState
from services.news_service import fetch_tech_news
from config.logger import get_logger

def search_news(state: AgentState):
    logger = get_logger("search_news")

    logger.info("Starting search news node")

    try:
        articles = fetch_tech_news()

        logger.info("Found %d articles", len(articles))

        return {
            "articles": articles
        }

    except Exception as e:
        logger.error("Error fetching news: %s", e)
        return {
            "error": str(e)
        }