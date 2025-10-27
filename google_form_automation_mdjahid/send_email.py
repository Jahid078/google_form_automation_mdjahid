# send_email.py
# Simple Flask endpoint that sends the assignment email with attachments.
# NOTE: Do NOT commit real credentials to GitHub.
# Use environment variables or a config file (this code reads from environment variables).
#
# Steps to use:
# 1) Install requirements: pip install -r requirements.txt
# 2) Create a Gmail App Password and set environment variables:
#    export SENDER_EMAIL='youremail@gmail.com'
#    export SENDER_PASSWORD='your_app_password'
#    (On Windows use set ...)
# 3) Place confirmation.png and resume.pdf in the project root before hitting the endpoint.
#
# Endpoint:
# GET /send-assignment  -> sends email to tech@themedius.ai with CC hr@themedius.ai

import os
from flask import Flask, jsonify
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication

app = Flask(__name__)

TECH_EMAIL = "tech@themedius.ai"
HR_EMAIL = "hr@themedius.ai"

@app.route("/send-assignment")
def send_assignment():
    sender_email = os.getenv("SENDER_EMAIL")
    sender_password = os.getenv("SENDER_PASSWORD")
    if not sender_email or not sender_password:
        return jsonify({"error": "Set SENDER_EMAIL and SENDER_PASSWORD environment variables"}), 400

    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = TECH_EMAIL
    msg['Cc'] = HR_EMAIL
    msg['Subject'] = "Python (Selenium) Assignment - Md Jahid"

    body = """Dear Team,

Please find attached my submission for the Python (Selenium) assignment.

1. Screenshot of the form filled via code (attached).
2. Source code: https://github.com/mdjahid786/google-form-automation (replace with your repo link)
3. Documentation: README.md in the repo.
4. Resume: Attached (resume.pdf).
5. Work samples: https://github.com/mdjahid786 (replace with your links)
6. Availability: Yes, available full time (10 AM - 7 PM) for next 3-6 months.

Verification Code: GNFPYC

Regards,
Md Jahid
"""
    msg.attach(MIMEText(body, "plain"))

    # Attach files if present
    attachments = []
    for fname in ["confirmation.png", "resume.pdf"]:
        if os.path.exists(fname):
            with open(fname, "rb") as f:
                part = MIMEApplication(f.read(), Name=fname)
            part['Content-Disposition'] = f'attachment; filename="{fname}"'
            msg.attach(part)
            attachments.append(fname)

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(sender_email, sender_password)
            server.send_message(msg)
        return jsonify({"status": "Email sent", "attachments": attachments})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
