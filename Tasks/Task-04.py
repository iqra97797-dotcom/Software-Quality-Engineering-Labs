from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

try:
    driver.get("https://example.com")
    time.sleep(2)
    print("Title:", driver.title)

    paragraphs = driver.find_elements(By.TAG_NAME, "p")
    for i, p in enumerate(paragraphs, 1):
        print(f"Paragraph {i}:", p.text)

    links = driver.find_elements(By.TAG_NAME, "a")
    print("Total Links:", len(links))
    for link in links:
        print("Link text:", link.text, "| HREF:", link.get_attribute("href"))
finally:
    driver.quit()