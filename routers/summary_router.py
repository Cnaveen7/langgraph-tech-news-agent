from langgraph.graph import END
from state import AgentState
from config.logger import get_logger


def route_summary(state: AgentState):
    """
    Route the summary node to the next node based on the state
    
    Args:
        state (AgentState): The state of the agent
        
    Returns:
        str: The name of the next node to visit
    """
    logger = get_logger("summary_router")

    # Success path
    if not state["error"]:
        logger.info("No error found, routing to create_email")
        return "create_email"

    # Retry path
    if state["retry_count"] < 3:
        logger.info("Error found, retrying")
        return "retry_summary"

    # Give up
    logger.info("Max retries reached, ending")
    return END