import os
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
lines = []

try:
    driver.get("https://www.w3schools.com/html/html_forms.asp")
    inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='text']")

    header = f"Total text inputs found: {len(inputs)}"
    print(header)
    lines.append(header)

    for i, el in enumerate(inputs, 1):
        attr = (
            el.get_attribute("id")
            or el.get_attribute("name")
            or el.get_attribute("placeholder")
            or "none"
        )
        msg = f"{i}. attr={attr}"
        print(msg)
        lines.append(msg)

    os.makedirs("Output/results", exist_ok=True)
    with open("Output/results/ex5_css_inputs_result.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
finally:
    driver.quit()