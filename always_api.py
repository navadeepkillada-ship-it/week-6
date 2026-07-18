import requests
city = "London"
API_key = "27f41b8963dce813a44b0c9eda535486"

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_key}&units=metric"

response = requests.get(url)
if response.status_code == 200:
    print("we hit the API")
    data = response.json()
    print('weather is', data["weather"][0]["description"])
    print('temperature is', data["main"]["temp"])
    print('humidity is', data["main"]["humidity"])
else:
    print("Error:", response.status_code)
    print(response.text)   