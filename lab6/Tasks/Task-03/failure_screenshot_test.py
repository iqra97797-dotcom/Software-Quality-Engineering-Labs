import os
import time
import unittest
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

CHROME_PATH = r"C:\Users\TECH TREASURE\.cache\selenium\chrome\win64\158.0.8127.107\chrome.exe"
DRIVER_PATH = r"C:\Users\TECH TREASURE\.cache\selenium\chromedriver\win64\158.0.8127.107\chromedriver.exe"
OUT_DIR = r"C:\Users\TECH TREASURE\OneDrive\Desktop\lab1\Software-Quality-Engineering-Labs\lab6\Output\screenshots"


class FailureTimestampScreenshotTest(unittest.TestCase):
    def setUp(self):
        os.makedirs(OUT_DIR, exist_ok=True)
        options = Options()
        options.binary_location = CHROME_PATH
        options.add_argument("--start-maximized")
        service = Service(DRIVER_PATH)
        self.driver = webdriver.Chrome(service=service, options=options)

    def _capture_on_failure(self, label):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filepath = os.path.join(OUT_DIR, f"failure_{label}_{timestamp}.png")
        self.driver.save_screenshot(filepath)
        print(f"Failure screenshot saved -> {filepath}")

    def test_intentional_title_mismatch(self):
        try:
            self.driver.get("https://www.selenium.dev")
            time.sleep(2)
            self.assertIn("NonExistentExpectedTitle", self.driver.title)
        except AssertionError:
            self._capture_on_failure("title_mismatch")
            raise

    def tearDown(self):
        if hasattr(self, "driver"):
            self.driver.quit()


if __name__ == "__main__":
    unittest.main()
