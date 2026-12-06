from selenium import webdriver
import time

driver = webdriver.Chrome()

try:
    driver.get("https://www.google.com")
    time.sleep(2)
    print("Title:", driver.title)
    print("Current URL:", driver.current_url)
    print("Page Source Length:", len(driver.page_source))
finally:
    driver.quit()