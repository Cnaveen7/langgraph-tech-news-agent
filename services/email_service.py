import os
import smtplib

from email.mime.text import MIMEText
from dotenv import load_dotenv


load_dotenv()


def send_email(subject: str, body: str):

    sender = os.getenv("EMAIL_ADDRESS")
    password = os.getenv("EMAIL_PASSWORD")

    msg = MIMEText(body)

    msg["Subject"] = subject
    msg["From"] = sender
    msg["To"] = sender

    with smtplib.SMTP("smtp.gmail.com", 587) as server:

        # Upgrade connection to encrypted TLS
        server.starttls()

        # Authenticate using Gmail App Password
        server.login(sender, password)

        # Send email
        server.send_message(msg)

    return True