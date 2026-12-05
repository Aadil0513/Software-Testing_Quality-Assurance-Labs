# example 02
import selenium
import time

from selenium import webdriver

driver = webdriver.Chrome()

driver.maximize_window()
driver.get("https://www.python.org")
print("Current URL:", driver.current_url)
print("Page Title:", driver.title)
time.sleep(2)
driver.quit()