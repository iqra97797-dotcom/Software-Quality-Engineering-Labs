from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

options = Options()
options.binary_location = r"C:\Users\TECH TREASURE\.cache\selenium\chrome\win64\158.0.8127.107\chrome.exe"
options.add_argument("--start-maximized")

service = Service(r"C:\Users\TECH TREASURE\.cache\selenium\chromedriver\win64\158.0.8127.107\chromedriver.exe")

driver = webdriver.Chrome(service=service, options=options)

try:
    # Apply a 10-second implicit wait globally.
    driver.implicitly_wait(10)
    driver.get("https://demoqa.com/dynamic-properties")

    # Locate the button that becomes enabled after a delay.
    btn = driver.find_element(By.ID, "enableAfter")
    print("Button text:", btn.text)
finally:
    driver.quit()
