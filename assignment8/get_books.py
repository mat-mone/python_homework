from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

import pandas as pd
import json

# Task 1: Check robots.txt to Ensure Policy Compliance
# checked https://books.toscrape.com/robots.txt. and compared with https://durhamcounty.bibliocommons.com/robots.txt.

# Task 2: Understanding HTML and the DOM for Books to Scrape

# Task 3: Write a Program to Extract this Data

# load Books to Scrape homepage
driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
driver.get("https://books.toscrape.com/")

# find all the article elements on the page for the book listings
articles = driver.find_elements(By.CSS_SELECTOR, "article.product_pod")
print(len(articles))

# create an empty list called results
results = []

# add dict values to this list for each book, then create a dict that stores the three values, then append that dict to results list.

for article in articles:
    title = article.find_element(By.CSS_SELECTOR, "h3 a").get_attribute("title")

    price = article.find_element(By.CLASS_NAME, "price_color").text

    rating_classes = article.find_element(By.CLASS_NAME, "star-rating").get_attribute("class").split()

    rating = rating_classes[1]

    results.append({
        "Title": title,
        "Price": price,
        "Rating": rating
    })

# create a DataFrame from the list of dicts & print the DataFrame
articles_df = pd.DataFrame(results)
print(articles_df)

# Task 4: Write out the Data

# write DataFrame to csv
articles_df.to_csv("assignment8/get_books.csv", index=False)

# write results list to Json
with open("assignment8/get_books.json", "w") as json_file:
    json.dump(results, json_file, indent=2)


# Task 5: Ethical Web Scraping
# see ethical_scraping.txt file


# Task 6: Scraping Structured Data
#see owasp_top_10.py file and challenges.txt file