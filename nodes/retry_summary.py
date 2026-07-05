from config.logger import get_logger
from state import AgentState

def retry_summary(state: AgentState):
    logger = get_logger("retry_summary")

    logger.info("Starting retry summary node")

    retry_count = state["retry_count"] + 1

    logger.info("Retry attempt: %d", retry_count)

    return {
        "retry_count": retry_count,
        "error": ""
    }