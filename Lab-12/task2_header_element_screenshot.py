from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 10)

try:
    driver.get("https://www.python.org")

    header = wait.until(
        EC.visibility_of_element_located((By.TAG_NAME, "header"))
    )
    filename = "header_screenshot.png"
    header.screenshot(filename)
    print(f"Header screenshot saved -> {filename}")
finally:
    driver.quit()