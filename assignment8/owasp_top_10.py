from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException

import pandas as pd
import csv

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))

driver.get("https://top10.owasp.org/2025/")

vulnerabilities = []

try:
    top10_h3 = driver.find_element(By.CSS_SELECTOR, "[id='top-102025-list']")

    top10_ol = top10_h3.find_element(By.XPATH, "following-sibling::ol[1]")

    links = top10_ol.find_elements(By.CSS_SELECTOR, "a")

    print(len(links))

    
    for link in links:
        title = link.text.strip()
        href = link.get_attribute("href")

        print(f"{title:} {href}")

        if title and href:
            vulnerabilities.append({
                "Title": title,
                "URL": href
            })

except NoSuchElementException:
    print("Top 10 list not found.")

# create DataFrame
owasp_df = pd.DataFrame(vulnerabilities)

# write to csv
owasp_df.to_csv("assignment8/owasp_top_10.csv", index=False)