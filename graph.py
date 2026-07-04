from langgraph.graph import StateGraph, START, END

from state import AgentState
from nodes.search_news import search_news
from nodes.summarize_news import summarize_news
from nodes.create_email import create_email
from nodes.send_email import send_email_node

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

builder.add_edge(
    "search_news",
    "summarize_news"
)

builder.add_edge(
    "summarize_news",
    "create_email"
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