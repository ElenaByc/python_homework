
# Task 6: Scrape OWASP Top 10:2025

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd

# Set up Chrome WebDriver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

try:
    # Open the OWASP Top 10:2025 website
    driver.get("https://top10.owasp.org/2025/")

    # Find the 10 vulnerability links
    links = driver.find_elements(
        By.XPATH,
        "//h3[@id='top-102025-list']/following-sibling::ol[1]/li/a"
    )

    results = []

    # Extract the title and URL of each vulnerability
    for link in links:
        title = link.text.strip()
        href = link.get_attribute("href")

        results.append({
            "Title": title,
            "Href": href
        })

    # Create and display a DataFrame
    df = pd.DataFrame(results)
    print(df)

    # Save data to CSV
    df.to_csv("owasp_top_10.csv", index=False)

finally:
    driver.quit()
