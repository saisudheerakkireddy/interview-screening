import random
import os
import smtplib
from email.message import EmailMessage

def generate_otp() -> str:
    """Generate a 6-digit OTP."""
    return str(random.randint(100000, 999999))

def send_otp_email(email: str, otp: str):
    """
    Send OTP to candidate.
    TODO: Replace this lightweight SMTP support with a robust provider integration.
    """
    smtp_enabled = os.getenv("SMTP_ENABLED", "false").lower() == "true"

    if smtp_enabled and os.getenv("SMTP_HOST"):
        try:
            msg = EmailMessage()
            msg["Subject"] = "Your Verification OTP"
            msg["From"] = os.getenv("SMTP_FROM", os.getenv("SMTP_USER", "no-reply@example.com"))
            msg["To"] = email
            msg.set_content(f"Your OTP is {otp}. It will expire in 10 minutes.")

            host = os.getenv("SMTP_HOST")
            port = int(os.getenv("SMTP_PORT", "587"))
            username = os.getenv("SMTP_USER", "")
            password = os.getenv("SMTP_PASS", "")
            use_tls = os.getenv("SMTP_USE_TLS", "true").lower() == "true"

            with smtplib.SMTP(host, port, timeout=10) as server:
                if use_tls:
                    server.starttls()
                if username and password:
                    server.login(username, password)
                server.send_message(msg)
            return
        except Exception as exc:
            print(f"SMTP send failed, falling back to console OTP output: {exc}")

    print(f"========= OTP for {email}: {otp} =========")
