from state import AgentState
from services.gemini_service import summarize_articles


def summarize_news(state: AgentState):

    print("\n=== SUMMARIZE NEWS NODE ===")

    try:
        summary = summarize_articles(
            state["articles"]
        )

        print("Summary generated")

        return {
            "summary": summary
        }

    except Exception as e:

        return {
            "error": str(e)
        }