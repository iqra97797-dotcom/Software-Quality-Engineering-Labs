import os
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
try:
    driver.get("https://www.wikipedia.org")
    links = driver.find_elements(By.TAG_NAME, "a")
    result_text = f"Total anchor (<a>) links on Wikipedia homepage: {len(links)}"
    print(result_text)
    os.makedirs("Output/results", exist_ok=True)
    with open("Output/results/ex3_links_result.txt", "w", encoding="utf-8") as f:
        f.write(result_text + "\n")
finally:
    driver.quit()
