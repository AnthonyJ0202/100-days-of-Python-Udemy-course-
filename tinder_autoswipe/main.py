from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
facebook_email = "seoinjp040202@gmail.com"
facebook_psw = "Seoin0202"
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=chrome_options)
driver.get("https://tinder.com/app/recs")

time.sleep(1)
login_button = driver.find_element(By.LINK_TEXT, 'Log in')
login_button.click()

time.sleep(1)
facebook_login = driver.find_element(By.XPATH, '//*[@id="s608155990"]/div/div[1]/div/div[2]/div/div/div[2]/div[2]/span/div[3]/button')
facebook_login.click()

base_window = driver.window_handles[0]
fb_login_window = driver.window_handles[1]
driver.switch_to.window(fb_login_window)
print(driver.title)

time.sleep(1)
email = driver.find_element(By.XPATH, '//*[@id="email"]')
email.send_keys(facebook_email)
password = driver.find_element(By.XPATH, '//*[@id="pass"]')
password.send_keys(facebook_psw)

login_button = driver.find_element(By.XPATH, '//*[@id="loginbutton"]')
login_button.click()
time.sleep(1)

continue_as = driver.find_element(By.XPATH, '//*[@id="mount_0_0_YJ"]/div/div/div/div/div/div/div[1]/div[3]/div/div/div/div/div/div/div[2]/div/div/div[1]/div/div/div/div[1]/div/div/div/div/div/div[1]/div/span/span')
continue_as.click()

driver.switch_to.window(base_window)
time.sleep(3)
allow_location_button = driver.find_element(By.XPATH, value='//*[@id="modal-manager"]/div/div/div/div/div[3]/button[1]')
allow_location_button.click()

notifications_button = driver.find_element(By.XPATH, value='//*[@id="modal-manager"]/div/div/div/div/div[3]/button[2]')
notifications_button.click()

for n in range(100):
    time.sleep(1)
    left_swipe = driver.find_element(By.CSS_SELECTOR, value=".itsAMatch a")
    left_swipe.click()