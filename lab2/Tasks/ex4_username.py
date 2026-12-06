import os
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
lines = []

try:
    driver.get("https://the-internet.herokuapp.com/login")

    el_id = driver.find_element(By.ID, "username")
    msg1 = f"Found username by ID: {el_id.tag_name}"
    print(msg1)
    lines.append(msg1)

    el_name = driver.find_element(By.NAME, "username")
    msg2 = f"Found username by NAME: {el_name.get_attribute('name')}"
    print(msg2)
    lines.append(msg2)

    el_css = driver.find_element(By.CSS_SELECTOR, "input#username")
    msg3 = f"Found username by CSS_SELECTOR: {el_css.get_attribute('id')}"
    print(msg3)
    lines.append(msg3)

    os.makedirs("Output/results", exist_ok=True)
    with open("Output/results/ex4_username_result.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
finally:
    driver.quit()