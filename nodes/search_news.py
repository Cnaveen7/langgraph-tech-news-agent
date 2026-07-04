from state import AgentState
from services.news_service import fetch_tech_news


def search_news(state: AgentState):

    print("\n=== SEARCH NEWS NODE ===")

    try:
        articles = fetch_tech_news()

        print(f"Found {len(articles)} articles")

        return {
            "articles": articles
        }

    except Exception as e:

        return {
            "error": str(e)
        }