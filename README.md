Weather CLI 🌤️

A simple Python command-line app that fetches real-time weather data using the OpenWeatherMap API.

Features:

Fetches current weather for any city

Displays temperature, humidity, wind speed, and weather description

Handles invalid city names gracefully

Get Your API Key:

Go to OpenWeatherMap and create a free account.

After signing up, log in and go to the API keys section.

Copy your API key and paste it inside your .env file like this:

OWM_API_KEY=your_api_key_here


Requirements:

Python 3.8+

Install dependencies: pip install requests python-dotenv

How to Run:

Download the files (utils.py and weather_cli.py) into the same folder.

Make sure you have Python installed.

Create a .env file in the same folder and put your API key inside it like this:

OWM_API_KEY=your_api_key_here

Start the program by running weather_cli.py.

Example Usage:

Enter a city name: Lagos

Fetching weather data for lagos...

Weather in Lagos:

Temperature: 24°C

Humidity: 87%

Wind: 3 km/h

Outside description: scattered clouds


















