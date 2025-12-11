import requests

response = requests.get("https://creativecodermm.com/")
print(response.status_code)
print(response.text)