import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def create_driver():
    options = Options()
    options.binary_location = r"C:\Users\TECH TREASURE\.cache\selenium\chrome\win64\158.0.8127.107\chrome.exe"
    options.add_argument("--start-maximized")
    service = Service(r"C:\Users\TECH TREASURE\.cache\selenium\chromedriver\win64\158.0.8127.107\chromedriver.exe")
    return webdriver.Chrome(service=service, options=options)


# 1. Measure Implicit Wait time to locate dynamic element
imp_driver = create_driver()
try:
    imp_driver.implicitly_wait(10)
    imp_driver.get("https://demoqa.com/dynamic-properties")

    start_imp = time.perf_counter()
    imp_btn = imp_driver.find_element(By.ID, "enableAfter")
    imp_elapsed = time.perf_counter() - start_imp
    print(f"[Implicit Wait] Located 'enableAfter' in {imp_elapsed:.2f}s | Text: {imp_btn.text}")
finally:
    imp_driver.quit()


# 2. Explicit Wait: interact with dynamically enabled & visible elements + measure time
exp_driver = create_driver()
try:
    exp_driver.get("https://demoqa.com/dynamic-properties")
    wait = WebDriverWait(exp_driver, 15)

    start_exp = time.perf_counter()
    btn = wait.until(EC.element_to_be_clickable((By.ID, "enableAfter")))
    exp_elapsed = time.perf_counter() - start_exp
    btn.click()
    print(f"[Explicit Wait] 'enableAfter' clickable in {exp_elapsed:.2f}s and clicked.")

    elem = wait.until(EC.visibility_of_element_located((By.ID, "colorChange")))
    print("[Explicit Wait] Color change element visible:", elem.text)

    print("\n--- Comparison Summary ---")
    print("Implicit Wait polls globally for DOM presence; Explicit Wait waits for specific conditions (clickable/visible) with clearer control.")
finally:
    exp_driver.quit()
