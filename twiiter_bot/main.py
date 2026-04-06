from selenium import webdriver
from selenium.webdriver.common.by import By
import time
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)
PROMISED_DOWN = 150
PROMISED_UP = 10
chrome_driver_path = "/users/seoinjeong/Development/chromedriver"
twitter_email = "seoinjp040202@gmail.com"
twitter_password = ""
class InternetSpeedTwitterBot:
    def __init__(self):
        self.driver = webdriver.Chrome(options=chrome_options)
        self.down = 0
        self.up = 0

    def get_internet_speed(self):
        self.driver.get("https://www.speedtest.net/")
        go_button = self.driver.find_element(By.CLASS_NAME, "start-text")
        go_button.click()
        time.sleep(60)
        self.down = self.driver.find_element(By.XPATH, '//*[@id="container"]/div[1]/div[3]/div/div/div/div[2]/div[2]/div/div[4]/div/div[3]/div/div/div[2]/div[1]/div[1]/div/div[2]/span')
        self.up = self.driver.find_element(By.XPATH, '//*[@id="container"]/div[1]/div[3]/div/div/div/div[2]/div[2]/div/div[4]/div/div[3]/div/div/div[2]/div[1]/div[2]/div/div[2]/span')
        print(f"down: {self.down.text}")
        print(f"up: {self.up.text}")
        self.driver.quit()

    def tweet_at_provider(self):
        self.driver.get("https://x.com/home")
        down = float(self.down.text)
        up = float(self.up.text)
        if down > PROMISED_DOWN or up > PROMISED_UP:
            pass

bot = InternetSpeedTwitterBot()
bot.get_internet_speed()
bot.tweet_at_provider()