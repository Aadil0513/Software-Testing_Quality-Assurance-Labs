from datetime import datetime
import os
import unittest
from selenium import webdriver


class FailureScreenshotTest(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        os.makedirs("screenshots", exist_ok=True)

    def test_intentional_title_mismatch(self):
        try:
            self.driver.get("https://www.wikipedia.org")
            expected_title = "NonExistentTitleForFailureDemo"
            assert expected_title in self.driver.title, (
                f"Expected '{expected_title}' in title, got '{self.driver.title}'"
            )
        except AssertionError:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = os.path.join("screenshots", f"failure_{timestamp}.png")
            self.driver.save_screenshot(filename)
            print(f"Test failed! Saved timestamped screenshot -> {filename}")
            raise

    def tearDown(self):
        self.driver.quit()


if __name__ == "__main__":
    unittest.main()