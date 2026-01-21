import csv
from datetime import datetime
import os

FILE_NAME = "price_history.csv"

def save_price(product_name, price):
    file_exists = os.path.isfile(FILE_NAME)

    with open(FILE_NAME, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["Date", "Product Name", "Price"])

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            product_name,
            price
        ])
