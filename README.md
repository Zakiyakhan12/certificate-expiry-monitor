# Certificate Expiry Monitoring System

## Overview
This project monitors SSL certificate expiry for multiple websites and sends email alerts if a certificate is close to expiring.

## Features
- Check SSL certificate expiry date
- Monitor multiple websites
- Send email alerts before expiry
- Avoid hardcoded secrets by using environment variables

## Tech Stack
- Python
- SMTP for email alerts
- `ssl` and `socket` from the Python standard library

## Project Structure
```text
certificate-expiry-monitor/
|-- main.py
|-- email_alert.py
|-- requirements.txt
|-- README.md
```

## Configuration
Set the following environment variables before running:

```powershell
$env:SENDER_EMAIL="your_email@gmail.com"
$env:RECEIVER_EMAIL="receiver_email@gmail.com"
$env:EMAIL_APP_PASSWORD="your_app_password"
$env:WEBSITES="google.com,github.com,stackoverflow.com"
$env:ALERT_DAYS="7"
```

## How to Run
```powershell
python main.py
```

## Notes
- Use an app password if you are sending mail through Gmail.
- If email settings are not provided, the script still checks certificates and prints results without sending alerts.
