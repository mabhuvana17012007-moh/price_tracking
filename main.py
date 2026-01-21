import schedule
import time
from scraper import get_product_details
from email_alert import send_email
from price_history import save_price

print("==================== Amazon Price Tracke ====================")

product_url = input("Enter Amazon Product URL: ")
target_price = int(input("Enter Target Price: "))

sender_email = input("Enter YOUR Gmail ID: ")
sender_password = input("Enter YOUR Gmail App Password: ")
receiver_email = input("Enter Receiver Email ID: ")

def check_price():
    try:
        product_name, current_price = get_product_details(product_url)

        print(f"Checked Price: ₹{current_price}")

        # Save price to CSV
        save_price(product_name, current_price)
        if current_price > target_price:
            diff = current_price - target_price
            print(f"Price is ₹{diff} higher than target price.")
        else:
            diff = target_price - current_price
            print(f"Price dropped by ₹{diff} below target price.")

        if current_price <= target_price:
            send_email(
                sender_email,
                sender_password,
                receiver_email,
                product_name,
                current_price,
                target_price,
                product_url,
                diff
            )
            print("Target price reached. Email sent.")           
            return schedule.CancelJob

    except Exception as e:
        print("Error:", e)

schedule.every(1).seconds.do(check_price)

print("Tracking started... Price history will be saved to CSV.")

while True:
    schedule.run_pending()
    time.sleep(1)
