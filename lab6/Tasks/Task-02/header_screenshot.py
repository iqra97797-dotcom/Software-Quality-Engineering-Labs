from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

CHROME_PATH = r"C:\Users\TECH TREASURE\.cache\selenium\chrome\win64\158.0.8127.107\chrome.exe"
DRIVER_PATH = r"C:\Users\TECH TREASURE\.cache\selenium\chromedriver\win64\158.0.8127.107\chromedriver.exe"
OUT_FILE = r"C:\Users\TECH TREASURE\OneDrive\Desktop\lab1\Software-Quality-Engineering-Labs\lab6\Output\screenshots\task-02-header.png"

options = Options()
options.binary_location = CHROME_PATH
options.add_argument("--start-maximized")

service = Service(DRIVER_PATH)
driver = webdriver.Chrome(service=service, options=options)

try:
    driver.get("https://www.selenium.dev")
    wait = WebDriverWait(driver, 15)

    target = None
    candidates = driver.find_elements(By.CSS_SELECTOR, "header, nav")
    for el in candidates:
        rect = el.rect
        if el.is_displayed() and rect.get("width", 0) > 0 and rect.get("height", 0) > 0:
            target = el
            break

    if target is None:
        target = wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", target)
    target.screenshot(OUT_FILE)
    print(f"Header screenshot saved -> {OUT_FILE}")
finally:
    driver.quit()
