import smtplib
import ssl
from email.message import EmailMessage

def send_email(sender_email, sender_password, receiver_email,
               product, price, target, url,diff):

    msg = EmailMessage()
    msg["Subject"] = "Amazon Price Drop Alert!"
    msg["From"] = sender_email
    msg["To"] = receiver_email

    msg.set_content(
        f"""
Good News!

Product Name : {product}
Current Price: ₹{price}
Target Price : ₹{target}
Difference   : ₹{diff}

Buy Now:
{url}
"""
    )

    context = ssl.create_default_context()

    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
        server.login(sender_email, sender_password)
        server.send_message(msg)
