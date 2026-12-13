from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

options = Options()
options.binary_location = r"C:\Users\TECH TREASURE\.cache\selenium\chrome\win64\158.0.8127.107\chrome.exe"
options.add_argument("--start-maximized")

service = Service(r"C:\Users\TECH TREASURE\.cache\selenium\chromedriver\win64\158.0.8127.107\chromedriver.exe")

driver = webdriver.Chrome(service=service, options=options)

try:
    driver.get("https://demoqa.com/alerts")

    driver.find_element(By.ID, "confirmButton").click()

    WebDriverWait(driver, 10).until(EC.alert_is_present())
    alert = driver.switch_to.alert

    print("Confirm text:", alert.text)
    alert.accept()
    result_text = driver.find_element(By.ID, "confirmResult").text
    print("Result:", result_text)
finally:
    driver.quit()