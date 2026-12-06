import os
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
lines = []

try:
    driver.get("https://www.w3schools.com/html/html_tables.asp")
    cell = driver.find_element(By.XPATH, "//table//tr[3]/td[2]")

    msg = f"Row 3, Column 2 cell text: {cell.text}"
    print(msg)
    lines.append(msg)

    os.makedirs("Output/results", exist_ok=True)
    with open("Output/results/ex6_xpath_cell_result.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
finally:
    driver.quit()