# 🌦️ Weather Information App

A simple Python application that fetches real-time weather information for any city using the OpenWeatherMap API.

## Features

* Fetch current weather details for any city
* Display city and country
* Show weather condition
* Temperature and feels-like temperature
* Humidity
* Wind speed
* Simple command-line interface

## Requirements

* Python 3.x
* Requests library

Install the required package:

```bash
pip install requests
```

## Setup

1. Get a free API key from OpenWeatherMap.
2. Open `weather.py`.
3. Replace the placeholder API key with your own:

```python
api_key = "YOUR_API_KEY"
```

## Usage

Run the application:

```bash
python weather.py
```

Enter a city name when prompted:

```text
Enter City to fetch Weather info: Hyderabad
```

## Example Output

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
