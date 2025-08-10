import requests
from datetime import datetime

API_KEY = "67c5c6037f6f3dbfe963fdf18259023a"

def format_time(timestamp):
    return datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d %H:%M:%S')

def get_coordinates(city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}"
    res = requests.get(url)
    if res.status_code == 200:
        data = res.json()
        lat = data["coord"]["lat"]
        lon = data["coord"]["lon"]
        return lat, lon, data
    else:
        return None, None, None

cities_input = input("Enter city names (comma-separated): ")
cities = [city.strip() for city in cities_input.split(',')]

for city in cities:
    print("\n" + "=" * 50)
    print(f"Weather Report for: {city}")
    print("=" * 50)

    lat, lon, current_data = get_coordinates(city)

    if not lat or not lon:
        print("City not found or error occurred.")
        continue

    temperature = current_data["main"]["temp"]
    feels_like = current_data["main"]["feels_like"]
    humidity = current_data["main"]["humidity"]
    pressure = current_data["main"]["pressure"]
    wind_speed = current_data["wind"]["speed"]
    description = current_data["weather"][0]["description"].capitalize()
    sunrise = format_time(current_data["sys"]["sunrise"])
    sunset = format_time(current_data["sys"]["sunset"])

    print(f"Current Temperature: {temperature}°C (Feels like {feels_like}°C)")
    print(f"Condition: {description}")
    print(f"Humidity: {humidity}%")
    print(f"Pressure: {pressure} hPa")
    print(f"Wind Speed: {wind_speed} m/s")
    print(f"Sunrise: {sunrise}")
    print(f"Sunset: {sunset}")

print("\nDone.")