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
    driver.get("https://the-internet.herokuapp.com/javascript_alerts")
    driver.maximize_window()

    # 1. Simple JS Alert
    driver.find_element(By.XPATH, "//button[text()='Click for JS Alert']").click()
    alert = wait.until(EC.alert_is_present())
    lines.append(f"JS Alert text: {alert.text}")
    alert.accept()
    time.sleep(0.3)
    lines.append(f"Result after JS Alert: {driver.find_element(By.ID, 'result').text}")

    # 2. JS Confirm (Dismiss)
    driver.find_element(By.XPATH, "//button[text()='Click for JS Confirm']").click()
    confirm = wait.until(EC.alert_is_present())
    lines.append(f"JS Confirm text: {confirm.text}")
    confirm.dismiss()
    time.sleep(0.3)
    lines.append(f"Result after JS Confirm dismiss: {driver.find_element(By.ID, 'result').text}")

    # 3. JS Prompt (Send text & Accept)
    driver.find_element(By.XPATH, "//button[text()='Click for JS Prompt']").click()
    prompt = wait.until(EC.alert_is_present())
    lines.append(f"JS Prompt text: {prompt.text}")
    prompt.send_keys("Iqra Lab 3")
    prompt.accept()
    time.sleep(0.3)
    lines.append(f"Result after JS Prompt: {driver.find_element(By.ID, 'result').text}")

    for line in lines:
        print(line)

    os.makedirs("Output/results", exist_ok=True)
    with open("Output/results/ex6_alerts_result.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

finally:
    driver.quit()