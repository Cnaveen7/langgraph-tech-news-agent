from langgraph.graph import END


def route_news(state):

    articles = state["articles"]

    if len(articles) > 0:
        return "summarize_news"

    return END