import requests

url = "http://127.0.0.1:50001/upload"
files = {"image": open("b-logo.png", "rb")}  # replace with your image path

response = requests.post(url, files=files)
print(response.json())