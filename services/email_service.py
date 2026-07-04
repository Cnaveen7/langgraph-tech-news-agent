import smtplib

from email.mime.text import MIMEText
from config.settings import settings

def send_email(subject: str, body: str):

    sender = settings.EMAIL_ADDRESS
    password = settings.EMAIL_PASSWORD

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