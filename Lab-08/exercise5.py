
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()



# ===========> Exercise 5 — Find Text Inputs with CSS Selector <===========


try:
    driver.get("https://www.w3schools.com/html/html_forms.asp")

    text_inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='text']")
    print("Total text input elements found:", len(text_inputs))

    for idx, field in enumerate(text_inputs, start=1):
        identifier = (
            field.get_attribute("id")
            or field.get_attribute("name")
            or field.get_attribute("placeholder")
            or "(no id/name/placeholder)"
        )
        print(f"Input #{idx} -> id: {field.get_attribute('id')}, name: {field.get_attribute('name')}, identifier: {identifier}")
finally:
    driver.quit()