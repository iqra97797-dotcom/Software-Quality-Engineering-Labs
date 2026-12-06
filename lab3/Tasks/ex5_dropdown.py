import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 15)
lines = []

try:
    driver.get("https://the-internet.herokuapp.com/dropdown")
    driver.maximize_window()

    dropdown_el = wait.until(EC.presence_of_element_located((By.ID, "dropdown")))
    select = Select(dropdown_el)

    all_options = [opt.text.strip() for opt in select.options]
    lines.append(f"Total options: {len(all_options)}")
    lines.append(f"All options: {all_options}")

    initial_selected = select.first_selected_option.text.strip()
    lines.append(f"Initial selected option: {initial_selected}")

    # Select Option 1 by value
    select.select_by_value("1")
    time.sleep(0.5)
    after_val_1 = select.first_selected_option.text.strip()
    lines.append(f"After select_by_value('1'): {after_val_1}")

    # Select Option 2 by visible text
    select.select_by_visible_text("Option 2")
    time.sleep(0.5)
    after_text_2 = select.first_selected_option.text.strip()
    lines.append(f"After select_by_visible_text('Option 2'): {after_text_2}")

    for line in lines:
        print(line)

    os.makedirs("Output/results", exist_ok=True)
    with open("Output/results/ex5_dropdown_result.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

finally:
    driver.quit()