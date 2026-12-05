


from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()


# =========> Exercises 3 <========
try:
    driver.get("https://www.wikipedia.org/")
    links = driver.find_elements(By.TAG_NAME, "a")
    print("Total links on Wikipedia homepage:", len(links))
finally:
    driver.quit()















