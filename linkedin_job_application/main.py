from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=chrome_options)
driver.get("https://www.linkedin.com/jobs/search/?currentJobId=4203874436&f_AL=true&f_E=1&geoId=103925994&keywords=python&origin=JOB_SEARCH_PAGE_SEARCH_BUTTON&refresh=true")
sign_in = driver.find_element(By.CLASS_NAME, "sign-in-modal__outlet-btn")
sign_in.click()
time.sleep(2)
email_input = driver.find_element(By.CLASS_NAME, "base-sign-in-modal_session_key")
email_input.send_keys("seoinjp040202@gmail.com")
password_input = driver.find_element(By.ID, "base-sign-in-modal_session_password")
password_input.send_keys("Seoin0202")