import requests

login_data = {
    'username': 'shane',
    'password': 'password1234'
}
response = requests.post("http://example.com/login", data=login_data)
if response.text.find("sbt") != -1:
    print("success")