
import selenium
import time

from selenium import webdriver

driver = webdriver.Chrome()

# =============>Exercise 4 — Browser History<================
# 1. Launch Chrome
driver = webdriver.Chrome()
driver.maximize_window()

# 2. Open three different web pages in sequence
driver.get("https://google.com")
time.sleep(2)

driver.get("https://wikipedia.org")
time.sleep(2)

driver.get("https://python.org")
time.sleep(2)

# 3. Use back() twice
driver.back()  # Wapas Wikipedia par jayega
time.sleep(1)
driver.back()  # Wapas Google par jayega
time.sleep(2)

# 4. Print the current page title after the Back operations
print("Title after going back twice:", driver.title)

# 5. Use forward() once
driver.forward()  # Aagay Wikipedia par jayega
time.sleep(2)

# 6. Print the current page title again
print("Title after going forward once:", driver.title)

# 7. Close the browser
driver.quit()