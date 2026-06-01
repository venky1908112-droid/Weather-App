import requests

def get_weather(city):
    url = "https://api.openweathermap.org/data/2.5/weather"
    api_key = "d3787bb4aac362820b7caf9d9997ff45"  # your API key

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

city=input("Enter City to fetch Weather info: ")
get_weather(city)