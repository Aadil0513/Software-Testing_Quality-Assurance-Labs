from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 10)

try:
    driver.get("https://demoqa.com/alerts")

    confirm_btn = wait.until(EC.element_to_be_clickable((By.ID, "confirmButton")))
    driver.execute_script("arguments[0].click();", confirm_btn)

    wait.until(EC.alert_is_present())
    confirm = driver.switch_to.alert
    print("Confirm text:", confirm.text)
    confirm.dismiss()  # Cancel button press karein

    result = wait.until(EC.visibility_of_element_located((By.ID, "confirmResult")))
    print("Page result:", result.text)
finally:
    driver.quit()