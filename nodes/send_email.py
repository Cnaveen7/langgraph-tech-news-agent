from state import AgentState
from services.email_service import send_email
from config.logger import get_logger


def send_email_node(state: AgentState):

    logger = get_logger("send_email_node")
    logger.info("Starting send email node")

    try:

        send_email(
            subject="Daily Tech News Summary",
            body=state["email_body"]
        )

        logger.info("Email sent successfully")

        return {
            "email_sent": True
        }

    except Exception as e:
        logger.error("Error sending email: %s", e)
        return {
            "error": str(e),
            "email_sent": False
        }