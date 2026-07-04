from services.email_service import send_email


send_email(
    subject="LangGraph Test",
    body="Hello from my first LangGraph project!"
)

print("Email sent")