import requests
from datetime import datetime
import os
today = datetime.now()
APP_ID = os.environ["NUT_APP_ID"]
API_KEY = os.environ["NUT_APP_KEY"]

nutrition_endpoint = "https://trackapi.nutritionix.com/v2/natural/exercise"
headers = {
    "x-app-id": APP_ID,
    "x-app-key": API_KEY
}

nutrition_params = {
    "query": input("What exercise did you do today?: "),
    "weight_kg": 57,
    "height_cm": 170,
    "age": 21
}

response = requests.post(url=nutrition_endpoint, json=nutrition_params, headers=headers)
print(response.json())
exercise = response.json()["exercises"]
print(exercise)
header_sheety = {
    "Authorization": "Basic QW50aG9ueXNqOlNlb2luMDIwMg=="
}
sheety_endpoint = "https://api.sheety.co/2fc8f409f8c3eb30c40ccab9f8427774/myWorkouts/workouts"
for list in exercise:
    sheety_params = {
        "workout": {
            "date": today.strftime("%x"),
            "time": today.strftime("%X"),
            "exercise": list["name"].title(),
            "duration": list["duration_min"],
            "calories": list["nf_calories"],
        }
    }

    response_sheety = requests.post(url=sheety_endpoint, json=sheety_params, headers=header_sheety)
    print(response_sheety.text)