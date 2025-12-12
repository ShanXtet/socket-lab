import requests
header = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3"}
parameter = "q=login&lang=en"
response = requests.get("http://w3schools.com/", headers=header, params=parameter)

if response.status_code == 200:
    print("Request was successful.")
    print("Response Content:", response.text)
elif response.status_code == 404:
    print("Error 404: Resource not found.")
else:
    print(f"Error {response.status_code}: Unable to fetch the resource.")