import selenium
import time

from selenium import webdriver

# driver = webdriver.Chrome()


# example 01
# driver.get("https://www.google.com")
# print("Title:", driver.title)
# time.sleep(2)
# # Navigate to Wikipedia
# driver.get("https://www.wikipedia.org")
# print("Title:", driver.title)
# time.sleep(2)
# # Go Back
# driver.back()
# print("After Back:", driver.title)
# time.sleep(2)
# # Go Forward
# driver.forward()
# print("After Forward:", driver.title)
# time.sleep(2)
# # Refresh
# driver.refresh()
# print("After Refresh:", driver.title)
# time.sleep(2)
# # Close the browser
# driver.quit()

# example 02
# driver.maximize_window()
# driver.get("https://www.python.org")
# print("Current URL:", driver.current_url)
# print("Page Title:", driver.title)
# time.sleep(2)
# driver.quit()




#==========> Exercises 3–6 <==================

# driver = webdriver.Chrome()
# driver.maximize_window()


# driver.get("https://tester.test.io/")
# print("Title", driver.title)
# print("currentURL", driver.current_url)
# time.sleep(2)

# # Website 2
# driver.get("https://python.org")
# print("Website 2 Title:", driver.title)
# print("Website 2 URL:", driver.current_url)
# time.sleep(2)

# # Website 3
# driver.get("https://github.com")
# print("Website 3 Title:", driver.title)
# print("Website 3 URL:", driver.current_url)
# time.sleep(2)

# # 4. Use back() twice and print the current page title
# driver.back()  # Wapas Python.org par jayega
# time.sleep(1)
# driver.back()  # Wapas Wikipedia.org par jayega
# time.sleep(2)
# print("Title after going back twice:", driver.title)

# # 5. Use forward() once and print the current page title
# driver.forward()  # Aagay Python.org par jayega
# time.sleep(2)
# print("Title after going forward once:", driver.title)

# # 6. Close the browser using quit()
# driver.quit()




# =============>Exercise 4 — Browser History<================
# 1. Launch Chrome
# driver = webdriver.Chrome()
# driver.maximize_window()

# # 2. Open three different web pages in sequence
# driver.get("https://google.com")
# time.sleep(2)

# driver.get("https://wikipedia.org")
# time.sleep(2)

# driver.get("https://python.org")
# time.sleep(2)

# # 3. Use back() twice
# driver.back()  # Wapas Wikipedia par jayega
# time.sleep(1)
# driver.back()  # Wapas Google par jayega
# time.sleep(2)

# # 4. Print the current page title after the Back operations
# print("Title after going back twice:", driver.title)

# # 5. Use forward() once
# driver.forward()  # Aagay Wikipedia par jayega
# time.sleep(2)

# # 6. Print the current page title again
# print("Title after going forward once:", driver.title)

# # 7. Close the browser
# driver.quit()




# =================> Exercise 5 — Refresh Verification <================

# driver = webdriver.Chrome()
# driver.maximize_window()
# driver.get("https://wikipedia.org")
# time.sleep(2)

# # 2. Store the page title in a variable before refresh
# title_before_refresh = driver.title
# print("Title before refresh:", title_before_refresh)

# # 3. Refresh the page using refresh()
# driver.refresh()
# time.sleep(2)

# # 4. Store the page title again after refresh
# title_after_refresh = driver.title
# print("Title after refresh:", title_after_refresh)

# # 5 & 6. Compare the two titles and print the result
# if title_before_refresh == title_after_refresh:
#     print("Verification Passed: The title remained the same before and after refresh.")
# else:
#     print("Verification Failed: The title changed after refresh.")

# # 7. Close the browser
# driver.quit()





# ===========>Exercise 6 — Complete Navigation Test<====================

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