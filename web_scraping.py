import requests
from bs4 import BeautifulSoup

# URL of the product page
url = "https://www.amazon.in/s?k=smartphone"

# Send request to webpage
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Accept-Language": "en-US,en;q=0.5"
}

response = requests.get(url, headers=headers)

# Check if page loaded
if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")

    # Find products
    products = soup.find_all("div", {"data-component-type": "s-search-result"})

    print("\nExtracted Product Details:\n")

    for item in products[:10]:  # first 10 products
        # Product Name
        name = item.h2.text.strip() if item.h2 else "No Title"

        # Product Price
        price_element = item.find("span", class_="a-price-whole")
        price = price_element.text if price_element else "Price Not Available"

        # Rating
