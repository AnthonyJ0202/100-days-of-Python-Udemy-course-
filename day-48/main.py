from selenium import webdriver
from selenium.webdriver.common.by import By

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=chrome_options)
# driver.get("https://appbrewery.github.io/instant_pot/")
#
# price_dollar = driver.find_element(By.CLASS_NAME, value="a-price-whole")
# price_cent = driver.find_element(By.CLASS_NAME, value="a-price-fraction")
#
# print(f"The price is {price_dollar.text}.{price_cent.text}")
#
# button = driver.find_element(By.XPATH, value='//*[@id="add-to-cart-button"]')
# print(f"{button.size}")

driver.get("https://www.python.org/")
events = {}
event_date_elements = driver.find_elements(By.CSS_SELECTOR, ".event-widget .menu li time")
event_title_elements = driver.find_elements(By.CSS_SELECTOR, ".event-widget .menu li a")
event_titles = [event.text for event in event_title_elements]
event_dates = [event.text for event in event_date_elements]
print(event_dates)
print(event_titles)
i = 0
while i < len(event_dates):
    events[i] = {"time": f"{event_dates[i]}", "name": f"{event_titles[i]}"}
    i += 1
print(events)
# driver.close() # closes the selected tab
driver.quit() # quit the program

