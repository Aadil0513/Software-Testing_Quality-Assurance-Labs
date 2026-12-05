from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

# ==========> Exercise 4 — Locate a Username Field <===========


try:
    driver.get("https://the-internet.herokuapp.com/login")

    # 1. By ID
    user_by_id = driver.find_element(By.ID, "username")
    print("Located username field using By.ID:", user_by_id.get_attribute("id"))

    # 2. By Name
    user_by_name = driver.find_element(By.NAME, "username")
    print("Located username field using By.NAME:", user_by_name.get_attribute("name"))

    # 3. By Relative XPath
    user_by_xpath = driver.find_element(By.XPATH, '//input[@id="username"]')
    print("Located username field using By.XPATH:", user_by_xpath.tag_name)
finally:
    driver.quit()