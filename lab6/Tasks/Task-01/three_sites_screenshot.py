import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

CHROME_PATH = r"C:\Users\TECH TREASURE\.cache\selenium\chrome\win64\158.0.8127.107\chrome.exe"
DRIVER_PATH = r"C:\Users\TECH TREASURE\.cache\selenium\chromedriver\win64\158.0.8127.107\chromedriver.exe"
OUT_DIR = r"C:\Users\TECH TREASURE\OneDrive\Desktop\lab1\Software-Quality-Engineering-Labs\lab6\Output\screenshots"

options = Options()
options.binary_location = CHROME_PATH
options.add_argument("--start-maximized")

service = Service(DRIVER_PATH)
driver = webdriver.Chrome(service=service, options=options)

sites = [
    ("wikipedia", "https://www.wikipedia.org"),
    ("example", "https://example.com"),
    ("demoqa", "https://demoqa.com"),
]

try:
    for name, url in sites:
        driver.get(url)
        time.sleep(2)
        filename = f"{OUT_DIR}\\task-01-{name}.png"
        driver.save_screenshot(filename)
        print(f"Saved {url} -> {filename}")
finally:
    driver.quit()
