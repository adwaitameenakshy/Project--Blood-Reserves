import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from database import fetch_query


# =========================
# CONFIG (use app password, not your real password)
# =========================

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

SENDER_EMAIL = "your_email@gmail.com"
SENDER_PASSWORD = "your_app_password"  # NOT normal password


# =========================
# SEND EMAIL FUNCTION
# =========================

def send_email(receiver_email, subject, message):
    try:
        msg = MIMEMultipart()
        msg["From"] = SENDER_EMAIL
        msg["To"] = receiver_email
        msg["Subject"] = subject

        msg.attach(MIMEText(message, "plain"))

        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)

        server.send_message(msg)
        server.quit()

        return True

    except Exception as e:
        print("Email failed:", e)
        return False


# =========================
# SEND NOTIFICATIONS FROM DB
# =========================

def send_pending_notifications():
    notifications = fetch_query("SELECT * FROM notifications WHERE status = 'pending'")

    for note in notifications:
        user_id = note["user_id"]
        message = note["message"]

        # fetch user email (donor or hospital)
        user = fetch_query(
            "SELECT email FROM donor_table WHERE donor_id = %s",
            (user_id,)
        )

        if not user:
            user = fetch_query(
                "SELECT email FROM hospital WHERE hospital_id = %s",
                (user_id,)
            )

        if not user:
            continue

        email = user[0]["email"]

        success = send_email(
            email,
            "Blood Bank Notification",
            message
        )

        if success:
            fetch_query(
                "UPDATE notifications SET status = 'sent' WHERE id = %s",
                (note["id"],)
            )
