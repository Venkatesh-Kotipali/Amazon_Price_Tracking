import requests
from bs4 import BeautifulSoup
from database import insert_data, get_last_price
from email_alert import send_email
import time

# Headers
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept-Language": "en-IN,en;q=0.9",
    "Accept-Encoding": "gzip, deflate, br",
    "Connection": "keep-alive"
}

# Product URLs
products = [
    "https://www.amazon.in/LG-Frost-Free-Inverter-Refrigerator-GL-B257HDSY/dp/B0BX4FBVQB",
    "https://www.amazon.in/Puma-Essentials-Regular-T-Shirt-Black/dp/B0D926S2RS",
    "https://www.amazon.in/OnePlus-Snapdragon%C2%AE-Battery-Lifetime-Warranty/dp/B0F5WTG8RG"
]

# Session
session = requests.Session()

for url in products:
    print("\nChecking:", url)

    try:
        time.sleep(2)

        response = session.get(url, headers=headers, timeout=15)

        if response.status_code != 200:
            print("Failed to open page")
            continue

        soup = BeautifulSoup(response.text, "html.parser")

        # ---------------- TITLE ----------------
        title_tag = soup.find("span", id="productTitle")

        if not title_tag:
            title_tag = soup.find("h1")

        title = title_tag.get_text(strip=True) if title_tag else "No Title"

        # ---------------- PRICE ----------------
        price_whole = soup.find("span", class_="a-price-whole")
        price_fraction = soup.find("span", class_="a-price-fraction")

        if price_whole:
            # remove commas + remove ending dot
            whole = (
                price_whole.get_text(strip=True)
                .replace(",", "")
                .replace(".", "")
                .strip()
            )

            if price_fraction:
                fraction = price_fraction.get_text(strip=True)
                price = whole + "." + fraction
            else:
                price = whole + ".00"

        else:
            price_tag = soup.find("span", class_="a-offscreen")

            if price_tag:
                price = (
                    price_tag.get_text(strip=True)
                    .replace("₹", "")
                    .replace(",", "")
                    .strip()
                )
            else:
                price = "0"

        print("Title:", title)
        print("Price:", price)

        # Skip blocked pages
        if title == "No Title" or price == "0":
            print("Amazon blocked request / data not found")
            continue

        # ---------------- CURRENT PRICE ----------------
        price_value = float(price)

        # ---------------- OLD PRICE ----------------
        old_price = get_last_price(title)

        if old_price:
            old_price = (
                old_price.replace("₹", "")
                .replace(",", "")
                .replace("Â", "")
                .strip()
            )

            old_price_value = float(old_price)

            if price_value < old_price_value:
                print("🔥 Price Dropped!")
                send_email(title, old_price, price)
            else:
                print("No change")

        # ---------------- SAVE TO DATABASE ----------------
        insert_data(title, price)

    except Exception as e:
        print("Error:", e)