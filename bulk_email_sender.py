import smtplib
import threading
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# ─────────────────────────────────────────────
#  CONFIGURATION — Edit these before running
# ─────────────────────────────────────────────

SENDER_EMAIL    = "your_email@gmail.com"       # Your Gmail address
SENDER_PASSWORD = "your_app_password_here"     # Gmail App Password (NOT your login password)
SMTP_SERVER     = "smtp.gmail.com"
SMTP_PORT       = 587

# ─────────────────────────────────────────────
#  RECIPIENTS — Add up to 10 (or more)
# ─────────────────────────────────────────────

RECIPIENTS = [
    "recipient1@example.com",
    "recipient2@example.com",
    "recipient3@example.com",
    "recipient4@example.com",
    "recipient5@example.com",
    "recipient6@example.com",
    "recipient7@example.com",
    "recipient8@example.com",
    "recipient9@example.com",
    "recipient10@example.com",
]

# ─────────────────────────────────────────────
#  EMAIL CONTENT — Edit your message here
# ─────────────────────────────────────────────

SUBJECT = "Your Subject Here"

BODY = """
Hello,

Write your message here. This exact email will be sent
to all recipients simultaneously.

Best regards,
Your Name
"""

# ─────────────────────────────────────────────
#  CORE FUNCTION — Sends email to one address
# ─────────────────────────────────────────────

def send_email(recipient):
    """Sends the email to a single recipient. Called by each thread."""
    try:
        # Build the email
        msg = MIMEMultipart()
        msg["From"]    = SENDER_EMAIL
        msg["To"]      = recipient
        msg["Subject"] = SUBJECT
        msg.attach(MIMEText(BODY, "plain"))

        # Connect and send
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.ehlo()
            server.starttls()                              # Encrypt the connection
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.sendmail(SENDER_EMAIL, recipient, msg.as_string())

        print(f"  ✅ Sent to: {recipient}")

    except Exception as e:
        print(f"  ❌ Failed for {recipient}: {e}")


# ─────────────────────────────────────────────
#  MAIN — Launches all threads simultaneously
# ─────────────────────────────────────────────

def send_bulk_emails():
    print(f"\n📧 Sending email to {len(RECIPIENTS)} recipients simultaneously...\n")

    threads = []

    # Create one thread per recipient
    for recipient in RECIPIENTS:
        thread = threading.Thread(target=send_email, args=(recipient,))
        threads.append(thread)

    # Start all threads at the same time
    for thread in threads:
        thread.start()

    # Wait for all threads to finish before exiting
    for thread in threads:
        thread.join()

    print(f"\n✅ Done! All emails processed.\n")


if __name__ == "__main__":
    send_bulk_emails()
