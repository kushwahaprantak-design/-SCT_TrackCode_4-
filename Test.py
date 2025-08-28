import requests
from bs4 import BeautifulSoup
import csv

def scrape_books(url: str, output_file: str = "products.csv") -> None:
    """
    Scrape product information (name, price, rating) from 'books.toscrape.com'
    and save it into a CSV file.
    """
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise error for non-200 status codes
    except requests.RequestException as e:
        print(f"❌ Failed to fetch the page: {e}")
        return

    soup = BeautifulSoup(response.text, "html.parser")

    try:
        with open(output_file, "w", newline="", encoding="utf-8") as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(["Product Name", "Price", "Rating"])  # CSV header

            # Loop through all products on the page
            for product in soup.select("article.product_pod"):
                name = product.h3.a.get("title", "No Name").strip()
                price = product.select_one("p.price_color").get_text(strip=True)
                rating_tag = product.find("p", class_="star-rating")
                rating = rating_tag["class"][1] if rating_tag and len(rating_tag["class"]) > 1 else "No Rating"

                writer.writerow([name, price, rating])

        print(f"✅ Data saved successfully to '{output_file}'")
    except Exception as e:
        print(f"⚠️ Error writing to CSV: {e}")


if __name__ == "__main__":
    scrape_books("http://books.toscrape.com/")
