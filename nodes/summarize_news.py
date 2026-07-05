from state import AgentState
from services.gemini_service import summarize_articles
from config.logger import get_logger


def summarize_news(state: AgentState):

    logger = get_logger("summarize_news")
    logger.info("Starting summarize news node")

    try:
        summary = summarize_articles(
            state["articles"]
        )

        logger.info("Summary generated")

        return {
            "summary": summary
        }

    except Exception as e:
        logger.error("Error summarizing news: %s", e)
        return {
            "error": str(e)
        }
    # return {
    #     "error": "Gemini API failed"
    # }