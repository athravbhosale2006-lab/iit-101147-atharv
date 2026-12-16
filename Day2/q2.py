




# Q2: Create a weather app that takes city input and displays forecast


import requests
import dotenv
import os

dotenv.load_dotenv()

# https://www.weatherapi.com/ api key
API_KEY = os.getenv('WEATHER_API_KEY')
url = "https://api.weatherapi.com/v1/current.json"

city =  input("Enter city name:")

param = {
    'key': API_KEY,
    'q': city
}

response = requests.get(url, params=param)

if response.status_code == 200:
    data =  response.json()
    print(data)

    print("City:", data["location"]["name"])
    print("Country:", data["location"]["country"])
    print("Temperature:",
              data["current"]["temp_c"], "°C")
    print("Weather:",
              data["current"]["condition"]["text"])
    print("Humidity:",
              data["current"]["humidity"], "%")
    print("Wind Speed:",
              data["current"]["wind_kph"], "km/h")
    print("Feels Like:",
              data["current"]["feelslike_c"], "°C")
else:
    print(response.status_code)