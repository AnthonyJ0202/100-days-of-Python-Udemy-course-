from bs4 import BeautifulSoup
import requests
import smtplib
import os
from dotenv import load_dotenv

load_dotenv()

set_price = 28.99
url = "https://www.amazon.com/Bluetooth-Headphones-KVIDIO-Microphone-Lightweight/dp/B09BF64J55/ref=sr_1_1_sspa?_encoding=UTF8&content-id=amzn1.sym.f0670b1b-e1fd-4c67-a2b1-b8a347243628&dib=eyJ2IjoiMSJ9.J9Ve4LCil8DnaXYyBVbJgFOwieGkWC8Haa23aW47NPizxIGjDjUYJv12eb1oaRdWTyn-HKK3gtIPzioShRGWpiwR6OMRWXAF0e4zhLq0NImGOwU0r8bB4XYcSHgQRq0ahGh4yjq6Pm_OtKFSCNgxdbvZk93UKqC5ZM70558JG4LckhlU2q7kN_eeQCCylAm6-mX0cXr51z8SekQ-6PRZdAazOhZ0uHjoe5ZFZqggIJI.1xGdOOXPZRhSXVHV-_j9N8jeUDqq3x9kndse42arkvY&dib_tag=se&keywords=headphones&pd_rd_r=5db2ecb9-367d-46e7-8012-bd4951892fae&pd_rd_w=bOg7Y&pd_rd_wg=Y5HOR&qid=1748694158&sr=8-1-spons&sp_csd=d2lkZ2V0TmFtZT1zcF9hdGY&th=1"
header = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36",
          "Accept-Language": "en-US,en;q=0.9"}
response = requests.get(url=url, headers=header)
instant_pot = response.text
soup = BeautifulSoup(instant_pot, "html.parser")
dollars = soup.find(name="span", class_="a-price-whole")
cents = soup.find(name="span", class_="a-price-fraction")
price = float(dollars.getText() + cents.getText())
print(price)
my_email = "seoin040202@gmail.com"
# if price < set_price:
#     with smtplib.SMTP(os.environ["SMTP_ADDRESS"]) as connection:
#         connection.starttls()
#         connection.login(user=os.environ["EMAIL_ADDRESS"], password=os.environ["EMAIL_PASSWORD"])
#         connection.sendmail(from_addr=os.environ["EMAIL_ADDRESS"], to_addrs=os.environ["EMAIL_ADDRESS"],
#                             msg=f"""Subject: Instant Pot Price Alert!\n\nInstant Pot Duo Plus 9-in-1 Electric Pressure Cooker, Slow Cooker, Rice Cooker, Steamer, Sauté, Yogurt Maker, Warmer & Sterilizer, Includes App With Over 800 Recipes, Stainless Steel, 3 Quart is now ${price}!\n
# https://appbrewery.github.io/instant_pot/""".encode("utf-8"))
