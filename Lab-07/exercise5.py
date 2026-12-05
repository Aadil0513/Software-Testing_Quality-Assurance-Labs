
# =================> Exercise 5 — Refresh Verification <================
import selenium
import time

from selenium import webdriver

driver = webdriver.Chrome()

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://wikipedia.org")
time.sleep(2)

# 2. Store the page title in a variable before refresh
title_before_refresh = driver.title
print("Title before refresh:", title_before_refresh)

# 3. Refresh the page using refresh()
driver.refresh()
time.sleep(2)

# 4. Store the page title again after refresh
title_after_refresh = driver.title
print("Title after refresh:", title_after_refresh)

# 5 & 6. Compare the two titles and print the result
if title_before_refresh == title_after_refresh:
    print("Verification Passed: The title remained the same before and after refresh.")
else:
    print("Verification Failed: The title changed after refresh.")

# 7. Close the browser
driver.quit()