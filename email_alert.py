import smtplib
from email.mime.text import MIMEText

def send_email(product, old_price, new_price):
    sender_email = "kotipallivenkatesh15@gmail.com"
    receiver_email = "kotipallivenkatesh15@gmail.com"
    app_password = "awih sncx gdrs qove"

    subject = "🔥 Price Dropped Alert!"
    body = f"""
Product: {product}
Old Price: {old_price}
New Price: {new_price}
"""

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = sender_email
    msg["To"] = receiver_email

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(sender_email, app_password)
        server.send_message(msg)

    print("📧 Email Sent!")