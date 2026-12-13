import time
from selenium import webdriver
from selenium.webdriver.common.by import By

d = webdriver.Chrome()
d.maximize_window()
try:
    d.get("https://demoqa.com/automation-practice-form")
    time.sleep(2)
    btn = d.find_element(By.ID, "submit")
    d.execute_script("arguments[0].scrollIntoView({block:'center'}); arguments[0].click();", btn)
    time.sleep(1)
    fn = d.find_element(By.ID, "firstName")
    msg = f"Exercise 1 border-color: {fn.value_of_css_property('border-color')}"
    print(msg)
    open(r"lab7\outputs\ex1.txt", "w").write(msg + "\n")
    d.save_screenshot(r"lab7\screenshots\ex1.png")
finally:
    d.quit()
