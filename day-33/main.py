import requests
from datetime import datetime
import smtplib
response = requests.get(url="http://api.open-notify.org/iss-now.json")
print(response)
data = response.json()["iss_position"]
print(data)
longitude = float(response.json()["iss_position"]["longitude"])
latitude = float(response.json()["iss_position"]["latitude"])

iss_position = (longitude, latitude)

current_lat = 33.239073
current_lng = 126.412693
parameters = {
    "lat": current_lat,
    "lng": current_lng,
    "formatted": 0
}

def iss_near():
    if latitude < current_lat + 5 and latitude > current_lat - 5 and longitude < current_lng + 5 and longitude > current_lng - 5:
        return True
    else:
        return False

response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
response.raise_for_status()
data = response.json()
print(data)

sunrise = int(data['results']['sunrise'].split("T")[1].split(":")[0])
sunset = int(data['results']['sunset'].split("T")[1].split(":")[0])

time_now = datetime.now()
hour = time_now.hour
if hour < sunrise and hour > sunset and iss_near():
    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(user="seoin040202@gmail.com",password="wjnm nvvu ouui nxbo")
        connection.sendmail(from_addr="seoin040202@gmail.com", to_addrs="seoin040202@gmail.com", msg="Subject: ISS is near you\n\nLook up! the ISS is above you right now!")
