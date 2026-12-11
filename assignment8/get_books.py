
# Task 3: Scrape books using Selenium

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd

# Set up Chrome WebDriver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

try:
    # Open the Books to Scrape website
    driver.get("https://books.toscrape.com/")

    # Find all book articles
    books = driver.find_elements(By.CSS_SELECTOR, "article.product_pod")

    results = []

    # Extract title, price, and rating for each book
    for book in books:
        title = book.find_element(By.CSS_SELECTOR, "h3 a").get_attribute("title")
        price = book.find_element(By.CSS_SELECTOR, "p.price_color").text
        rating_class = book.find_element(By.CSS_SELECTOR, "p.star-rating").get_attribute("class")
        rating = rating_class.split()[-1]

        results.append({
            "Title": title,
            "Price": price,
            "Rating": rating
        })

    # Create and display a DataFrame
    df = pd.DataFrame(results)
    print(df)

finally:
    driver.quit()
