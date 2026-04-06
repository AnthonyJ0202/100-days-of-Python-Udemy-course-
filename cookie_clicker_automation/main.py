from selenium import webdriver
from selenium.webdriver.common.by import By

import time
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=chrome_options)
driver.get("https://orteil.dashnet.org/experiments/cookie/")
cookie = driver.find_element(By.ID, "cookie")
panels = driver.find_elements(By.CSS_SELECTOR, "#store b")
stores = ([store.text.split() for store in panels])
stores.remove([])
stores = reversed(stores)
 # for store in stores:
#     print(store[:-2])
#     upgrade = driver.find_element(By.ID, f'buy{" ".join(store[:-2])}')
#     print(" ".join(store[:-2]))
timeout = time.time() + 5   # 5 seconds from now
five_min = time.time() + 60*5

while time.time() < five_min:
    cookie.click()
    if time.time() > timeout:
        money = driver.find_element(By.ID, "money")
        money_amount = money.text.replace(",", "")
        for price in stores:
            if int(money_amount) >= int(price[-1].replace(",", "")):
                driver.find_element(By.ID, f"buy{" ".join(price[:-2])}").click()
                pass


cookies_per_seconds = driver.find_element(By.ID, "cps")
print(cookies_per_seconds.text)
driver.quit()