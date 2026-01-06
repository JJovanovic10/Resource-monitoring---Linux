#!/usr/bin/env python3

import psutil
import time
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import logging

CPU_THRESHOLD = 80      # %
RAM_THRESHOLD = 80      # %
DISK_THRESHOLD = 80     # %

CHECK_INTERVAL = 10     # sekundi

# Email settings

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
EMAIL_SENDER = "sender@gmail.com"
EMAIL_PASSWORD = "APP_PASSWORD_OVDE"
EMAIL_RECEIVER = "receiver@gmail.com"

# Log file

LOG_FILE = "/var/log/resource_monitor.log"

# LOGGING

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# EMAIL function


def send_email_alert(subject, message):
    try:
        msg = MIMEMultipart()
        msg["From"] = EMAIL_SENDER
        msg["To"] = EMAIL_RECEIVER
        msg["Subject"] = subject

        msg.attach(MIMEText(message, "plain"))

        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(EMAIL_SENDER, EMAIL_PASSWORD)
        server.send_message(msg)
        server.quit()

        logging.info("Email alert sent.")

    except Exception as e:
        logging.error(f"Erorr while sending email: {e}")

# MONITORING PETLJA


def monitor():
    logging.info("Resource monitor servis started.")

    while True:
        cpu = psutil.cpu_percent(interval=1)
        ram = psutil.virtual_memory().percent
        disk = psutil.disk_usage("/").percent

        logging.info(f"CPU: {cpu}% | RAM: {ram}% | DISK: {disk}%")

        alerts = []

        if cpu > CPU_THRESHOLD:
            alerts.append(f"CPU usage high: {cpu}%")

        if ram > RAM_THRESHOLD:
            alerts.append(f"RAM usage high: {ram}%")

        if disk > DISK_THRESHOLD:
            alerts.append(f"Disk usage high: {disk}%")

        if alerts:
            message = "\n".join(alerts)
            send_email_alert("Resource Alert", message)

        time.sleep(CHECK_INTERVAL)

if __name__ == "__main__":
    monitor()
