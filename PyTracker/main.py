import requests
from datetime import datetime
TOKEN = "whatevsdkjsnca13#@!!@"
USERNAME = "anthonysj"
pixela_endpoint = "https://pixe.la/v1/users"
user_params = {
    "token": TOKEN,
    "username": USERNAME,
    "agreeTermsOfService": "yes",
    "notMinor": "yes"
}
response = requests.post(url=pixela_endpoint, json=user_params)
# print(response.text)

graph_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs"
graph_params = {
    "id": "graph1",
    "name": "course graph",
    "unit": "commit",
    "type": "int",
    "color": "ichou"
}
headers = {
    "X-USER-TOKEN": TOKEN
}
response_graph = requests.post(url=graph_endpoint,json=graph_params, headers=headers)
# print(response_graph.text)

today = datetime.today()

pixel_endpoint = f"https://pixe.la/v1/users/{USERNAME}/graphs/graph1"
pixel_params = {
    "date": today.strftime("%Y%m%d"),
    "quantity": input("Did you finish the course for today? type 1 if yes, 0 if no: "),
}
response_pixel = requests.post(url=pixel_endpoint, json=pixel_params, headers=headers)
print(response_pixel.text)

