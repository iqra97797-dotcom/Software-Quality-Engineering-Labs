import time
from selenium import webdriver
from selenium.webdriver.common.by import By

d = webdriver.Chrome()
d.maximize_window()
try:
    d.get("https://demoqa.com/automation-practice-form")
    time.sleep(2)
    box = d.find_element(By.ID, "userEmail")
    btn = d.find_element(By.ID, "submit")
    d.execute_script("arguments[0].scrollIntoView({block:'center'});", btn)
    lines = []
    for i, em in enumerate(["notanemail", "missing@", "@nodomain.com", "user@.com"], 1):
        box.clear()
        box.send_keys(em)
        d.execute_script("arguments[0].click();", btn)
        time.sleep(0.5)
        line = f"{em} -> {box.get_attribute('validationMessage')}"
        print(line)
        lines.append(line)
        d.save_screenshot(f"lab7\\screenshots\\ex2_{i}.png")
    box.clear()
    box.send_keys("test@example.com")
    lines.append("Valid: " + box.get_attribute("value"))
    d.save_screenshot(r"lab7\screenshots\ex2_valid.png")
    open(r"lab7\outputs\ex2.txt", "w").write("\n".join(lines) + "\n")
finally:
    d.quit()
