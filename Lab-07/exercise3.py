import selenium
import time

from selenium import webdriver


#==========> Exercises 3–6 <==================

driver = webdriver.Chrome()
driver.maximize_window()


driver.get("https://tester.test.io/")
print("Title", driver.title)
print("currentURL", driver.current_url)
time.sleep(2)

# Website 2
driver.get("https://python.org")
print("Website 2 Title:", driver.title)
print("Website 2 URL:", driver.current_url)
time.sleep(2)

# Website 3
driver.get("https://github.com")
print("Website 3 Title:", driver.title)
print("Website 3 URL:", driver.current_url)
time.sleep(2)

# 4. Use back() twice and print the current page title
driver.back()  # Wapas Python.org par jayega
time.sleep(1)
driver.back()  # Wapas Wikipedia.org par jayega
time.sleep(2)
print("Title after going back twice:", driver.title)

# 5. Use forward() once and print the current page title
driver.forward()  # Aagay Python.org par jayega
time.sleep(2)
print("Title after going forward once:", driver.title)

# 6. Close the browser using quit()
driver.quit()