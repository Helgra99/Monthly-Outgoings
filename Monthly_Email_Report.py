import json
from datetime import datetime
import smtplib
from email.message import EmailMessage
from pathlib import Path

# === CONFIG ===
BASE_DIR = Path(__file__).parent
JSON_FILE = BASE_DIR / "Outgoings.json"

EMAIL_ADDRESS = "<REDACTED_EMAIL_ADDRESS>"        
EMAIL_PASSWORD = "<REDACTED_APP_PASSWORD>"       
SEND_TO = "<REDACTED_RECIPIENT_EMAIL>"            

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 465

def load_outgoings(file_path):
    with open(file_path, 'r') as f:
        return json.load(f)

def create_email_body(outgoings):
    lines = [f"📅 Monthly Outgoings Report - {datetime.now().strftime('%B %Y')}\n"]
    total = 0.0
    for item in outgoings:
        name = item["name"]
        amount_str = item["amount"]
        lines.append(f"- {name}: {amount_str}")
        try:
            # Convert "£xx.xx" to float for total
            amount = float(amount_str.replace("£", "").strip())
            total += amount
        except ValueError:
            lines.append(f"  ⚠️ Skipped invalid amount for {name}")

    lines.append(f"\n💸 Total Monthly Cost: £{total:.2f}")
    return "\n".join(lines)

def send_email(subject, body):
    msg = EmailMessage()
    msg['Subject'] = subject
    msg['From'] = EMAIL_ADDRESS
    msg['To'] = SEND_TO
    msg.set_content(body)

    with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT) as smtp:
        smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        smtp.send_message(msg)

def main():
    outgoings = load_outgoings(JSON_FILE)
    body = create_email_body(outgoings)
    subject = f"📬 Monthly Outgoings Report - {datetime.now().strftime('%B')}"
    send_email(subject, body)
    print("Email sent successfully!")

if __name__ == "__main__":
    main()
