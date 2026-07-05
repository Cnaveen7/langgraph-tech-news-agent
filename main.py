from graph import graph


initial_state = {
    "query": "top tech news today",
    "articles": [],
    "summary": "",
    "email_body": "",
    "email_sent": False,
    "error": "",
    "retry_count": 0,
}


result = graph.invoke(initial_state)

print("\n=== FINAL STATE ===")
print(result)

print(graph.get_graph().draw_mermaid())