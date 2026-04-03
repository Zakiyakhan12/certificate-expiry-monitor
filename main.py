import os
import socket
import ssl
from datetime import datetime, timezone

from email_alert import send_email


def get_ssl_expiry_date(hostname, port=443, timeout=10):
    context = ssl.create_default_context()
    with socket.create_connection((hostname, port), timeout=timeout) as sock:
        with context.wrap_socket(sock, server_hostname=hostname) as ssock:
            cert = ssock.getpeercert()
            return datetime.strptime(
                cert["notAfter"], "%b %d %H:%M:%S %Y %Z"
            ).replace(tzinfo=timezone.utc)


def check_expiry(hostname, alert_days=7):
    try:
        expiry_date = get_ssl_expiry_date(hostname)
        now = datetime.now(timezone.utc)
        remaining_days = (expiry_date - now).days

        print(f"{hostname} expires in {remaining_days} days ({expiry_date.isoformat()})")

        if remaining_days <= alert_days:
            subject = f"SSL Expiry Alert for {hostname}"
            message = (
                f"Certificate for {hostname} is expiring in {remaining_days} days "
                f"on {expiry_date.isoformat()}."
            )
            send_email(subject, message)
    except Exception as exc:
        print(f"Error checking {hostname}: {exc}")


def load_websites():
    websites = os.getenv("WEBSITES", "google.com,github.com,stackoverflow.com")
    return [site.strip() for site in websites.split(",") if site.strip()]


if __name__ == "__main__":
    alert_days = int(os.getenv("ALERT_DAYS", "7"))

    for site in load_websites():
        check_expiry(site, alert_days=alert_days)
