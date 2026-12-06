import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 15)
lines = []

try:
    driver.get("https://demoqa.com/automation-practice-form")
    driver.maximize_window()

    first_name = wait.until(EC.presence_of_element_located((By.ID, "firstName")))
    last_name = driver.find_element(By.ID, "lastName")
    email = driver.find_element(By.ID, "userEmail")
    mobile = driver.find_element(By.ID, "userNumber")

    first_name.clear()
    first_name.send_keys("Iqra")

    last_name.clear()
    last_name.send_keys("Khalid")

    email.clear()
    email.send_keys("iqra.test@example.com")

    gender_label = driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-2']")
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", gender_label)
    time.sleep(0.5)
    gender_label.click()

    mobile.clear()
    mobile.send_keys("03001234567")

    results = [
        f"First Name: {first_name.get_attribute('value')}",
        f"Last Name: {last_name.get_attribute('value')}",
        f"Email: {email.get_attribute('value')}",
        f"Gender (Female) selected: {driver.find_element(By.ID, 'gender-radio-2').is_selected()}",
        f"Mobile Number: {mobile.get_attribute('value')}",
    ]

    for r in results:
        print(r)
        lines.append(r)

    os.makedirs("Output/results", exist_ok=True)
    with open("Output/results/ex3_registration_result.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

finally:
    driver.quit()