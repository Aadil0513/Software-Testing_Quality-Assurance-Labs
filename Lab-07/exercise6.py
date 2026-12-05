
# ===========>Exercise 6 — Complete Navigation Test<====================

import selenium
import time

from selenium import webdriver

driver = webdriver.Chrome()

# 1. Launch Chrome and maximize the browser window
driver = webdriver.Chrome()
driver.maximize_window()

# 2. Open the first website and print its title and current URL
driver.get("https://wikipedia.org")
print("First Website Title:", driver.title)
print("First Website URL:", driver.current_url)
time.sleep(2)

# 3. Navigate to a second website and print its title and current URL
driver.get("https://python.org")
print("Second Website Title:", driver.title)
print("Second Website URL:", driver.current_url)
time.sleep(2)

# 4. Use back() and print the current title
driver.back()
time.sleep(2)
print("Title after back():", driver.title)

# 5. Use forward() and print the current title
driver.forward()
time.sleep(2)
print("Title after forward():", driver.title)

# 6. Refresh the page and print the title again
driver.refresh()
time.sleep(2)
print("Title after refresh():", driver.title)

# 7. Close the browser using quit()
driver.quit()