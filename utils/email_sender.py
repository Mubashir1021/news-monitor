import smtplib
from email.mime.text import MIMEText

from config import (
    EMAIL_SENDER,
    EMAIL_PASSWORD,
    EMAIL_RECEIVER
)


def send_email(subject: str, body: str, subtype: str = "plain") -> None:
    """Send an email with the given subject and body.

    Raises exceptions from smtplib for the caller to handle/log.
    """
    EMAIL = EMAIL_SENDER
    PASSWORD = EMAIL_PASSWORD
    RECEIVER = EMAIL_RECEIVER

    msg = MIMEText(body, subtype, "utf-8")
    msg["Subject"] = subject
    msg["From"] = EMAIL
    msg["To"] = RECEIVER

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(EMAIL, PASSWORD)
        smtp.send_message(msg)