from langgraph.graph import StateGraph, START, END

from state import AgentState
from nodes.search_news import search_news
from nodes.summarize_news import summarize_news
from nodes.create_email import create_email
from nodes.send_email import send_email_node
from routers.news_router import route_news
from nodes.retry_summary import retry_summary
from routers.summary_router import route_summary

builder = StateGraph(AgentState)

builder.add_node(
    "search_news",
    search_news
)

builder.add_node(
    "summarize_news",
    summarize_news
)

builder.add_node(
    "retry_summary",
    retry_summary
)

builder.add_node(
    "create_email",
    create_email
)

builder.add_node(
    "send_email",
    send_email_node
)

builder.add_edge(
    START,
    "search_news"
)

builder.add_conditional_edges(
    "search_news",
    route_news,
    {
        "summarize_news": "summarize_news",
        END: END,
    }
)

builder.add_conditional_edges(
    "summarize_news",
    route_summary,
    {
        "create_email": "create_email",
        "retry_summary": "retry_summary",
        END: END,
    }
)

builder.add_edge(
    "retry_summary",
    "summarize_news"
)

builder.add_edge(
    "create_email",
    "send_email"
)

builder.add_edge(
    "send_email",
    END
)

graph = builder.compile()


# START
#    ↓
# search_news
#    ↓
# route_news
#    ↓
# summarize_news
#        |
#        |
#        V
#  route_summary
#       /      \
#      /        \
# success      failure
#     |            |
#     V            V
# create_email  retry_summary
#                   |
#                   |
#                   V
#             summarize_news