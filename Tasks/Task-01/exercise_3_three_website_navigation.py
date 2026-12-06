from selenium import webdriver
import time

driver = webdriver.Chrome()

try:
    websites = [
        "https://www.google.com",
        "https://www.wikipedia.org",
        "https://www.python.org",
    ]

    for site in websites:
        driver.get(site)
        time.sleep(2)
        print("Title:", driver.title)
        print("Current URL:", driver.current_url)
        print("-" * 40)

    driver.back()
    time.sleep(2)
    driver.back()
    time.sleep(2)
    print("Title after going back twice:", driver.title)

    driver.forward()
    time.sleep(2)
    print("Title after going forward once:", driver.title)
finally:
    driver.quit()