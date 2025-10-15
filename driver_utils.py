import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager

def init_driver():
    from selenium.webdriver.chrome.options import Options
    opts = Options()
    opts.add_argument("--disable-dev-shm-usage")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--window-size=1280,1600")
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=opts)
    return driver

def wait_for_cause_table(driver, timeout=300):
    """Wait until the real cause list table is detected"""
    print("\n--- ACTION REQUIRED ---")
    print("Browser opened. Fill CAPTCHA and submit if present.")
    print("Waiting for cause list table to appear...")

    wait = WebDriverWait(driver, timeout)
    start_time = time.time()
    while time.time() - start_time < timeout:
        tables = driver.find_elements(By.TAG_NAME, "table")
        for tbl in tables:
            rows = tbl.find_elements(By.TAG_NAME, "tr")
            if len(rows) > 1:
                headers = [th.text.strip() for th in rows[0].find_elements(By.TAG_NAME, "th")]
                if any("Case Type" in h or "Serial" in h for h in headers):
                    print("Cause list table detected!")
                    return driver.page_source
        time.sleep(1)

    print(f"Timeout ({timeout}s): Cause list not loaded.")
    driver.quit()
    exit()
