import time
from selenium import webdriver

websites = {
    "wikipedia": "https://www.wikipedia.org",
    "python": "https://www.python.org",
    "example": "https://example.com",
}

driver = webdriver.Chrome()
driver.maximize_window()

try:
    for name, url in websites.items():
        driver.get(url)
        time.sleep(2)
        filename = f"{name}_screenshot.png"
        driver.save_screenshot(filename)
        print(f"Saved screenshot for {url} -> {filename}")
finally:
    driver.quit()