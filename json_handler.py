import requests

response = requests.get("https://api.shodan.io/shodan/host/8.8.8.8?key=API_KEY")
data = response.json()
print(data["isp"])