# 🌦️ Weather Information App

A simple Python application that fetches real-time weather information for any city using the OpenWeatherMap API.

## Features

* Fetch current weather details for any city.
* Displays:

  * City and Country
  * Weather Condition
  * Temperature
  * Feels Like Temperature
  * Humidity
  * Wind Speed
* Simple command-line interface.

## Requirements

* Python 3.x
* Requests library

Install the required package:

```bash
pip install requests
```

## Setup

1. Get a free API key from OpenWeatherMap.
2. Replace the API key in the code:

```python
api_key = "YOUR_API_KEY"
```

## Usage

Run the program:

```bash
python weather.py
```

Enter a city name when prompted:

```text
Enter City to fetch Weather info: Hyderabad
```

Example Output:

```text
City       : Hyderabad, IN
Condition  : clear sky
Temperature: 32.4 °C
Feels like : 35.1 °C
Humidity   : 58%
Wind Speed : 3.6 m/s
```

## Project Structure

```text
weather-app/
│
├── weather.py
└── README.md
```

## Source Code

```python
import requests

def get_weather(city):
    url = "https://api.openweathermap.org/data/2.5/weather"
    api_key = "YOUR_API_KEY"

    params = {"q": city, "appid": api_key, "units": "metric"}
    response = requests.get(url, params=params)
    data = response.json()

    if response.status_code == 200:
        print(f"City       : {data['name']}, {data['sys']['country']}")
        print(f"Condition  : {data['weather'][0]['description']}")
        print(f"Temperature: {data['main']['temp']} °C")
        print(f"Feels like : {data['main']['feels_like']} °C")
        print(f"Humidity   : {data['main']['humidity']}%")
        print(f"Wind Speed : {data['wind']['speed']} m/s")
    else:
        print("Error:", data.get("message", "Unable to fetch weather"))

city = input("Enter City to fetch Weather info: ")
get_weather(city)
```

## Error Handling

If an invalid city name is entered:

```text
Error: city not found
```

## Future Improvements

* 5-day weather forecast
* Graphical User Interface (GUI)
* Weather icons
* Support for Fahrenheit and Kelvin
* Save weather reports to a file

## License

This project is open source and free to use.
