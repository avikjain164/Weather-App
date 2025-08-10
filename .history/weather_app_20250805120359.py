import requests
from datetime import datetime

API_KEY = "67c5c6037f6f3dbfe963fdf18259023a"

# Convert UNIX timestamp to human-readable time
def format_time(timestamp):
    return datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d %H:%M:%S')

# Get coordinates for a city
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

# Get detailed weather data using One Call API
def get_weekly_forecast(lat, lon):
    url = f"https://api.openweathermap.org/data/2.5/onecall?lat={lat}&lon={lon}&exclude=minutely,hourly,alerts&units=metric&appid={API_KEY}"
    res = requests.get(url)
    if res.status_code == 200:
        return res.json()
    else:
        return None

# Main Program
cities_input = input("Enter city names (comma-separated): ")
cities = [city.strip() for city in cities_input.split(',')]

for city in cities:
    print("\n" + "=" * 50)
    print(f"🌆 Weather Report for: {city}")
    print("=" * 50)

    lat, lon, current_data = get_coordinates(city)

    if not lat or not lon:
        print("❌ City not found or error occurred.")
        continue

    # CURRENT WEATHER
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

    # WEEKLY FORECAST
    print("\n📅 7-Day Forecast:")
    weekly_data = get_weekly_forecast(lat, lon)

    if weekly_data:
        for day in weekly_data["daily"]:
            date = datetime.fromtimestamp(day["dt"]).strftime('%A, %b %d')
            day_temp = day["temp"]["day"]
            night_temp = day["temp"]["night"]
            desc = day["weather"][0]["description"].capitalize()
            sunrise = format_time(day["sunrise"])
            sunset = format_time(day["sunset"])
            wind = day["wind_speed"]
            humidity = day["humidity"]

            print(f"\n🗓 {date}")
            print(f"🌤 Day: {day_temp}°C | 🌙 Night: {night_temp}°C")
            print(f"📌 Condition: {desc}")
            print(f"💧 Humidity: {humidity}% | 🌬 Wind: {wind} m/s")
            print(f"🌅 Sunrise: {sunrise} | 🌇 Sunset: {sunset}")

    else:
        print("⚠️ Could not retrieve weekly forecast.")

print("\n✅ Done.")
