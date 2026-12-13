import time, unittest
from selenium import webdriver
from selenium.webdriver.common.by import By

class Lab07Tasks(unittest.TestCase):
    def setUp(self):
        self.d = webdriver.Chrome()
        self.d.maximize_window()
        self.d.get("https://demoqa.com/automation-practice-form")
        time.sleep(2)

    def tearDown(self):
        self.d.quit()

    def test_19_empty_required(self):
        btn = self.d.find_element(By.ID, "submit")
        self.d.execute_script("arguments[0].scrollIntoView({block:'center'}); arguments[0].click();", btn)
        time.sleep(1)
        fn = self.d.find_element(By.ID, "firstName").value_of_css_property("border-color")
        ln = self.d.find_element(By.ID, "lastName").value_of_css_property("border-color")
        self.d.save_screenshot(r"lab7\screenshots\task19.png")
        with open(r"lab7\outputs\tasks_19_21.txt", "a", encoding="utf-8") as f:
            f.write(f"Task 19 -> firstName border: {fn}, lastName border: {ln}\n")

    def test_20_phone_no_letters(self):
        ph = self.d.find_element(By.ID, "userNumber")
        ph.clear()
        ph.send_keys("abcdefghi")
        time.sleep(0.5)
        val = ph.get_attribute("value")
        msg = ph.get_attribute("validationMessage")
        self.d.save_screenshot(r"lab7\screenshots\task20.png")
        with open(r"lab7\outputs\tasks_19_21.txt", "a", encoding="utf-8") as f:
            f.write(f"Task 20 -> value: '{val}' | validationMessage: '{msg}'\n")

    def test_21_password_mismatch(self):
        pwds = self.d.find_elements(By.CSS_SELECTOR, "input[type='password']")
        if len(pwds) >= 2:
            pwds[0].send_keys("Pass123!")
            pwds[1].send_keys("Pass999!")
            status = "Mismatched passwords entered into both password fields"
        else:
            status = "DemoQA form has no separate password confirmation field"
        self.d.save_screenshot(r"lab7\screenshots\task21.png")
        with open(r"lab7\outputs\tasks_19_21.txt", "a", encoding="utf-8") as f:
            f.write(f"Task 21 -> {status}\n")

if __name__ == "__main__":
    with open(r"lab7\outputs\tasks_19_21.txt", "w", encoding="utf-8") as f:
        f.write("")
    unittest.main(verbosity=2)
