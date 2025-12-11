import requests

parameters = {"q": "login", "lang": "en"}
response = requests.get("http://example.com/search", params=parameters)