from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 15)

try:
    driver.get("https://demoqa.com/dynamic-properties")

    # Dynamically enabled button ('enableAfter') ke clickable hone ka wait karein
    enable_after_btn = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )
    print("Button text:", enable_after_btn.text)
    print("Is button enabled before click?:", enable_after_btn.is_enabled())

    # Safe click (DemoQA ads/overlays se bachne ke liye JS click fallback bhi use kiya ja sakta hai)
    driver.execute_script("arguments[0].click();", enable_after_btn)
    print("Interacted with dynamically enabled button successfully.")

    # Extra check: 'visibleAfter' button (jo 5s baad appear hota hai)
    visible_after_btn = wait.until(
        EC.visibility_of_element_located((By.ID, "visibleAfter"))
    )
    print("Visible after 5s button text:", visible_after_btn.text)

finally:
    driver.quit()