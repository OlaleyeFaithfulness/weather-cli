import requests
import os
from dotenv import load_dotenv
import time
# Load API key from .env file
load_dotenv()
API_KEY = os.getenv("OWM_API_KEY")



#Fetch weather info from OpenWeather API
def fetch_weather(city):

    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {"q":city,
          "appid":API_KEY, #Replace with your own API key
          "units":"metric"
          }
    response = requests.get(url=url, params=params)

    if response.status_code == 200:
        data = response.json() #Return json data if request is successful
        return data
    else:
        print("Error! Something went wrong.")
        return None

#Access individual fields from the json
def weather_parser(data):
        temperature = data["main"]["temp"]
        wind = data["wind"]["speed"]
        humidity = data["main"]["humidity"]
        description = data["weather"][0]["description"]
        city = data["name"]

        # Print formatted weather info with slight pauses for readability
        print(f"Weather in {city}:")
        time.sleep(1)
        print(f"Temperature: {temperature}°C")
        time.sleep(1)
        print(f"Humidity: {humidity}%")
        time.sleep(1)
        print(f"Wind: {wind} km/h")
        time.sleep(1)
        print(f"Outside description: {description}")
























































































































































































