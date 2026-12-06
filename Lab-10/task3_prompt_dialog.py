from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 10)

try:
    driver.get("https://demoqa.com/alerts")

    prompt_btn = wait.until(EC.element_to_be_clickable((By.ID, "promtButton")))
    driver.execute_script("arguments[0].click();", prompt_btn)

    wait.until(EC.alert_is_present())
    prompt = driver.switch_to.alert
    print("Prompt message:", prompt.text)

    my_name = "Muhammad Aadil"
    prompt.send_keys(my_name)
    prompt.accept()

    result = wait.until(EC.visibility_of_element_located((By.ID, "promptResult")))
    print("Prompt response:", result.text)

    assert my_name in result.text, "Name not found in response!"
    print("Verification passed: Name appears in response text.")
finally:
    driver.quit()