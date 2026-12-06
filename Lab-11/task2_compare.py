import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def measure_implicit_wait():
    driver = webdriver.Chrome()
    try:
        driver.implicitly_wait(10)
        driver.get("https://demoqa.com/dynamic-properties")

        start = time.perf_counter()
        btn = driver.find_element(By.ID, "enableAfter")
        elapsed = time.perf_counter() - start

        print(f"[Implicit Wait] Located '{btn.text}' in {elapsed:.2f}s (enabled={btn.is_enabled()})")
        return elapsed
    finally:
        driver.quit()


def measure_explicit_wait():
    driver = webdriver.Chrome()
    try:
        driver.get("https://demoqa.com/dynamic-properties")

        start = time.perf_counter()
        btn = WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((By.ID, "enableAfter"))
        )
        elapsed = time.perf_counter() - start

        print(f"[Explicit Wait] Clickable '{btn.text}' in {elapsed:.2f}s (enabled={btn.is_enabled()})")
        return elapsed
    finally:
        driver.quit()


if __name__ == "__main__":
    imp_time = measure_implicit_wait()
    exp_time = measure_explicit_wait()

    print("\n--- Timing Summary ---")
    print(f"Implicit Wait time: {imp_time:.2f}s")
    print(f"Explicit Wait time: {exp_time:.2f}s")