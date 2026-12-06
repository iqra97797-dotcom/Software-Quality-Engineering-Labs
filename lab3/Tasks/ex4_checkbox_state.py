import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
lines = []

try:
    driver.get("https://the-internet.herokuapp.com/checkboxes")
    driver.maximize_window()
    time.sleep(1)

    checkboxes = driver.find_elements(By.CSS_SELECTOR, "#checkboxes input[type='checkbox']")
    cb = checkboxes[0]

    initial_state = cb.is_selected()
    lines.append(f"Initial state (is_selected): {initial_state}")

    cb.click()
    time.sleep(0.5)
    after_first = cb.is_selected()
    lines.append(f"After 1st click (is_selected): {after_first}")

    cb.click()
    time.sleep(0.5)
    after_second = cb.is_selected()
    lines.append(f"After 2nd click (is_selected): {after_second}")

    lines.append(f"Returned to initial state: {after_second == initial_state}")

    for line in lines:
        print(line)

    os.makedirs("Output/results", exist_ok=True)
    with open("Output/results/ex4_checkbox_result.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

finally:
    driver.quit()