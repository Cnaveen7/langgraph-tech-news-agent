from state import AgentState


def create_email(state: AgentState):

    print("\n=== CREATE EMAIL NODE ===")

    email_body = f"""
Subject: Daily Tech News Summary

Hello,

Here is today's technology news summary.

{state["summary"]}

Regards,
LangGraph News Agent
"""

    print("Email body created")

    return {
        "email_body": email_body
    }