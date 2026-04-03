import os
import smtplib
from email.mime.text import MIMEText


def send_email(subject, message):
    sender_email = os.getenv("SENDER_EMAIL")
    receiver_email = os.getenv("RECEIVER_EMAIL")
    password = os.getenv("EMAIL_APP_PASSWORD")

    if not sender_email or not receiver_email or not password:
        print("Email settings are missing. Skipping alert email.")
        return

    msg = MIMEText(message)
    msg["Subject"] = subject
    msg["From"] = sender_email
    msg["To"] = receiver_email

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(sender_email, password)
            server.send_message(msg)
        print("Alert email sent successfully")
    except Exception as exc:
        print(f"Failed to send email: {exc}")
