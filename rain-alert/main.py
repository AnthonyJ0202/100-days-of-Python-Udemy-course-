import requests
from twilio.rest import Client
account_sid = os.environ.get("TWILIO_ACCOUNT_SID")
auth_token = os.environ.get("TWILIO_AUTH_TOKEN")
import os

# from telesign.messaging import MessagingClient
# customer_id = os.getenv('CUSTOMER_ID', 'B14C9A0D-E8E3-4E25-A280-7E3CABFDFC58')
# api_key = os.getenv('API_KEY', 'E04SB9Kxkp7hJfULpeKHzbttECPgxE89V4hjJxEsEvXs4FcgTM8yNW80iqpfEUwCseAbKhpuGeSfyWojSvopLA==')
# phone_number = os.getenv('PHONE_NUMBER', '821041165429')


parameters = {
    "lat":33,
    "lon":126,
    "appid": os.environ.get("whatever"),
    "cnt": 4,
    "units": "metric"
}
print(parameters["appid"])
api_endpoint= f"https://api.openweathermap.org/data/2.5/forecast?"

response = requests.get(api_endpoint, params=parameters)
response.raise_for_status()
weather_data = response.json()

# for time in weather_data["list"]:
#     if time["weather"][0]["id"] < 600:
#         client = Client(account_sid, auth_token)
#         message = "Bring an Umbrella☔️"
#         message_type = "ARN"
#         messaging = MessagingClient(customer_id, api_key)
#         response = messaging.message(phone_number, message, message_type)
#         print(f"\nResponse:\n{response.body}\n")


