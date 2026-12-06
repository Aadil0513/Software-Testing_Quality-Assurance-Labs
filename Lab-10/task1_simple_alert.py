from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 10)

try:
    driver.get("https://demoqa.com/alerts")

    alert_btn = wait.until(EC.element_to_be_clickable((By.ID, "alertButton")))
    driver.execute_script("arguments[0].click();", alert_btn)

    wait.until(EC.alert_is_present())
    alert = driver.switch_to.alert
    print("Alert text:", alert.text)
    alert.accept()
    print("Alert accepted.")
finally:
    driver.quit()