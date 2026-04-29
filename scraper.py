import requests
from bs4 import BeautifulSoup

url = "http://books.toscrape.com/"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

book = soup.find("article", class_="product_pod")

title = book.h3.a["title"]
price = book.find("p", class_="price_color").text

print(title)
print(price)