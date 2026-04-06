from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from dotenv import load_dotenv

load_dotenv()

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=chrome_options)
# driver.get("https://en.wikipedia.org/wiki/Main_Page")
# number = driver.find_elements(By.CSS_SELECTOR, value=".articlecount li")
# lists = [whatev.text for whatev in number]
# print(lists)
driver.get("https://secure-retreat-92358.herokuapp.com/")
first_name = driver.find_element(By.CLASS_NAME, "top")
first_name.send_keys("Seoin")
last_name = driver.find_element(By.CLASS_NAME, "middle")
last_name.send_keys("Jeong")
email_address = driver.find_element(By.CLASS_NAME, "bottom")
email_address.send_keys("seoinjp040202@gmail.com")
sign_up = driver.find_element(By.CSS_SELECTOR, "form button")
sign_up.click()
# driver.quit()