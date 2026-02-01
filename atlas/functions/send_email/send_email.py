import smtplib
from email.mime.text import MIMEText


def send_email(smtp_server, port, username, password, to_email, subject, body):
    """Send email via SMTP."""
    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = username
    msg['To'] = to_email
    
    with smtplib.SMTP(smtp_server, port) as server:
        server.starttls()
        server.login(username, password)
        server.send_message(msg)