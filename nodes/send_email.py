from state import AgentState
from services.email_service import send_email


def send_email_node(state: AgentState):

    print("\n=== SEND EMAIL NODE ===")

    try:

        send_email(
            subject="Daily Tech News Summary",
            body=state["email_body"]
        )

        print("Email sent successfully")

        return {
            "email_sent": True
        }

    except Exception as e:

        return {
            "error": str(e),
            "email_sent": False
        }