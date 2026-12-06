from selenium import webdriver
import time

driver = webdriver.Chrome()

try:
    driver.get("https://example.com")
    time.sleep(2)
    print("Title:", driver.title)
    print("Current URL:", driver.current_url)
finally:
    driver.quit()