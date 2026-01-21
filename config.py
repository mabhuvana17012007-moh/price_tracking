# config.py

PRODUCT_URL = input("Enter Amazon Product URL: ")
TARGET_PRICE = float(input("Enter Target Price (₹): "))

SENDER_EMAIL = input("Enter Sender Email: ")
SENDER_PASSWORD = input("Enter Email App Password: ")
RECEIVER_EMAIL = input("Enter Receiver Email: ")

HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Accept-Language": "en-US,en;q=0.9"
}
