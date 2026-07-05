from typing import TypedDict, List, Dict

class AgentState(TypedDict):
    query: str
    articles: List[Dict]
    summary: str
    email_body: str
    email_sent: bool
    error: str
    retry_count: int